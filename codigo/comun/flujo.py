"""Reproduce un día de partidas de El Bestiario como un flujo de eventos (Parte III, Módulo 3).

Los eventos salen del simulador de partidas del Módulo 2 (lección 03-02-05): los mismos grupos,
partidas y encuentros que sus registros, pero sin las líneas cortadas. El productor los envía a Kafka como los enviaría el servidor del juego, al
ritmo del reloj del juego acelerado, y con lo que pasa en un sistema real, controlado por una semilla:

- desorden: algunos eventos llegan unos minutos tarde (nunca más de MAX_DELAY_MIN minutos de juego);
- repeticiones: algunos eventos se envían dos veces, como un productor que reintenta (la copia
  también llega dentro de ese retraso máximo);
- un parche (opcional): desde una hora, una criatura se vuelve más fuerte y los grupos pierden más;
- muy tardíos (opcional): unos pocos eventos llegan una hora tarde, para ver que se descartan.

Todo es reproducible: el desorden, las repeticiones y el parche dependen del identificador de cada
evento y de la semilla, no del momento del envío.

También escribe el día "verdadero": los eventos con el parche, sin desorden ni repeticiones. Es la
entrada del cálculo por lotes con el que se comprueban los resultados del flujo.

Uso, desde codigo/, con Kafka en marcha (lección 03-03-04):

    uv run python -m comun.flujo                          # el día por defecto, a velocidad 240
    uv run python -m comun.flujo --velocidad 0            # todo de golpe
    uv run python -m comun.flujo --parche                 # con el basilisco desequilibrado
    uv run python -m comun.flujo --escribir-verdad        # escribe también el día verdadero
"""

import argparse
import gzip
import hashlib
import json
import time
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from comun.formato import es
from comun.partidas import REPO_DIR, SEED, GameSimulator, load_creatures

DEFAULT_DAY = date(2026, 7, 18)  # un sábado de verano: unos 38.000 eventos
TOPIC = "partidas"
PARTITIONS = 6
STREAM_DIR = REPO_DIR / "proyectos" / "el-bestiario" / "datos" / "flujo"

DISORDER_RATE = 0.05  # fracción de eventos que llegan tarde
MAX_DELAY_MIN = 5.0  # retraso máximo de esos eventos, en minutos de juego
REPEAT_RATE = 0.01  # fracción de eventos que se envían dos veces
# Margen para los eventos tardíos de los consumidores (lecciones 07, 09 y 12): mayor que el retraso
# máximo, para que ningún evento normal se descarte
LATE_MARGIN_MIN = 10
VERY_LATE_MIN = 60.0  # retraso de los eventos "muy tardíos", más que el margen

PATCH_CREATURE = "basilisco"
PATCH_HOUR = 18
PATCH_RATE = 0.6  # fracción de las victorias contra la criatura que pasan a derrota


def unit(seed: int, key: str, salt: str) -> float:
    """Un número entre 0 y 1 que solo depende de la semilla, la clave y el uso: siempre el mismo."""
    digest = hashlib.blake2b(f"{seed}:{salt}:{key}".encode(), digest_size=8).digest()
    return int.from_bytes(digest, "big") / 2**64


def minute_of(event: dict) -> int:
    """El minuto del día del evento: "2026-07-18T18:05:00" da 1085."""
    return int(event["ts"][11:13]) * 60 + int(event["ts"][14:16])


def day_path(day: date, seed: int = SEED, scale: float = 1.0) -> Path:
    suffix = "" if (seed, scale) == (SEED, 1.0) else f"-s{seed}-e{scale:g}"
    return STREAM_DIR / f"dia-{day:%Y-%m-%d}{suffix}.jsonl.gz"


def load_day(day: date = DEFAULT_DAY, seed: int = SEED, scale: float = 1.0, cache_dir: Path | None = None) -> list[dict]:
    """Los eventos de un día, en orden, sin líneas cortadas ni repetidas.

    Genera el día con el simulador del Módulo 2 y lo guarda en datos/flujo/ para la próxima vez.
    No se leen los registros del Módulo 2 porque llevan líneas cortadas, que se perderían: así el día
    es el mismo en todos los equipos, tengan o no los registros. Generarlo tarda casi un minuto,
    porque el estado de los grupos depende de todos los días anteriores.
    """
    path = day_path(day, seed, scale)
    if cache_dir is not None:
        path = cache_dir / path.name
    if not path.exists():
        simulator = GameSimulator(load_creatures(), seed=seed, scale=scale, start=day, end=day)
        lines = next(lines for _, lines in simulator.iter_days())
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            gz.write(("\n".join(lines) + "\n").encode("utf-8"))
    with gzip.open(path, "rt", encoding="utf-8") as file:
        return [json.loads(line) for line in file.read().splitlines()]


def apply_patch(
    events: list[dict],
    creature: str = PATCH_CREATURE,
    hour: int = PATCH_HOUR,
    rate: float = PATCH_RATE,
    seed: int = SEED,
) -> list[dict]:
    """Desde la hora dada, convierte en derrotas una parte de las victorias contra la criatura.

    Corrige también las victorias del evento de fin de cada partida afectada. Devuelve eventos nuevos:
    no cambia los de entrada.
    """
    patched, lost = [], {}
    for event in events:
        if (
            event["tipo_evento"] == "encuentro"
            and event["criatura_id"] == creature
            and event["resultado"] == "victoria"
            and minute_of(event) >= hour * 60
            and unit(seed, event["evento_id"], "parche") < rate
        ):
            event = {**event, "resultado": "derrota"}
            lost[event["partida_id"]] = lost.get(event["partida_id"], 0) + 1
        patched.append(event)
    return [
        {**e, "victorias": e["victorias"] - lost[e["partida_id"]]}
        if e["tipo_evento"] == "fin_partida" and e["partida_id"] in lost
        else e
        for e in patched
    ]


@dataclass(frozen=True)
class Delivery:
    """Un envío: el evento y el minuto del juego en que llega a Kafka."""

    minute: float
    event: dict


def schedule(
    events: Iterable[dict],
    seed: int = SEED,
    disorder_rate: float = DISORDER_RATE,
    max_delay: float = MAX_DELAY_MIN,
    repeat_rate: float = REPEAT_RATE,
    very_late: int = 0,
) -> list[Delivery]:
    """Decide cuándo llega cada evento: con desorden, repeticiones y, si se piden, unos muy tardíos."""
    deliveries = []
    for event in events:
        key, minute = event["evento_id"], minute_of(event)
        delay = 0.0
        if unit(seed, key, "desorden") < disorder_rate:
            delay = max_delay * unit(seed, key, "retraso")
        deliveries.append(Delivery(minute + delay, event))
        if unit(seed, key, "repeticion") < repeat_rate:
            # La repetición llega después del original, pero también dentro del retraso máximo
            again = delay + (max_delay - delay) * unit(seed, key, "reintento")
            deliveries.append(Delivery(minute + again, event))
    if very_late:
        # Los primeros encuentros de la tarde, según su orden por la semilla
        candidates = sorted(
            (d for d in deliveries if d.event["tipo_evento"] == "encuentro" and d.minute >= 17 * 60),
            key=lambda d: unit(seed, d.event["evento_id"], "muy-tardio"),
        )[:very_late]
        chosen = {id(d) for d in candidates}
        deliveries = [Delivery(d.minute + VERY_LATE_MIN, d.event) if id(d) in chosen else d for d in deliveries]
    # Orden de llegada; a igual minuto, el orden original
    return [d for _, d in sorted(enumerate(deliveries), key=lambda pair: (pair[1].minute, pair[0]))]


def write_truth(events: list[dict], path: Path) -> None:
    """Escribe el día verdadero en JSON Lines: la entrada del cálculo por lotes."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        for event in events:
            file.write(json.dumps(event, ensure_ascii=False, separators=(",", ":")) + "\n")


def read_truth(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as file:
        return [json.loads(line) for line in file]


def truth_path(day: date = DEFAULT_DAY, patch: bool = False) -> Path:
    return STREAM_DIR / f"verdad-{day:%Y-%m-%d}{'-parche' if patch else ''}.jsonl"


def produce(deliveries: list[Delivery], topic: str = TOPIC, speed: float = 240.0, report_every: int = 60) -> float:
    """Envía los eventos a Kafka con la clave grupo_id, al ritmo del juego multiplicado por speed.

    Con speed 0, los envía todos de golpe. Cada report_every minutos de juego, escribe por dónde va.
    Devuelve los segundos que tardó.
    """
    from confluent_kafka import Producer

    from comun.kafka import config

    producer = Producer(config(**{"linger.ms": 20}))
    began = time.perf_counter()
    first = deliveries[0].minute if deliveries else 0.0
    next_report = (int(first) // report_every + 1) * report_every
    for sent, delivery in enumerate(deliveries, start=1):
        if speed:
            wait = (delivery.minute - first) * 60 / speed - (time.perf_counter() - began)
            if wait > 0:
                time.sleep(wait)
        if delivery.minute >= next_report:
            print(f"  {int(delivery.minute) // 60:02d}:{int(delivery.minute) % 60:02d} de juego: {es(sent)} eventos enviados")
            next_report += report_every
        event = delivery.event
        producer.produce(
            topic,
            key=event["grupo_id"].encode(),
            value=json.dumps(event, ensure_ascii=False, separators=(",", ":")).encode(),
        )
        producer.poll(0)  # atiende las confirmaciones sin esperar
    producer.flush()
    return time.perf_counter() - began


def main() -> None:
    parser = argparse.ArgumentParser(description="Envía a Kafka un día de partidas de El Bestiario.")
    parser.add_argument("--dia", type=date.fromisoformat, default=DEFAULT_DAY)
    parser.add_argument("--velocidad", type=float, default=240.0,
                        help="minutos de juego por minuto real (240: un día en unos 4 minutos; 0: de golpe)")
    parser.add_argument("--topic", default=TOPIC)
    parser.add_argument("--particiones", type=int, default=PARTITIONS)
    parser.add_argument("--no-recrear", action="store_true", help="no borra el topic antes de enviar")
    parser.add_argument("--parche", action="store_true", help=f"desequilibra una criatura desde las {PATCH_HOUR}:00")
    parser.add_argument("--criatura", default=PATCH_CREATURE, help="la criatura del parche (con tu propio catálogo)")
    parser.add_argument("--muy-tardios", type=int, default=0, help="eventos que llegan una hora tarde")
    parser.add_argument("--semilla", type=int, default=SEED)
    parser.add_argument("--escribir-verdad", action="store_true", help="escribe el día verdadero en datos/flujo/")
    args = parser.parse_args()

    events = load_day(args.dia, seed=args.semilla)
    if args.parche:
        events = apply_patch(events, creature=args.criatura, seed=args.semilla)
    deliveries = schedule(events, seed=args.semilla, very_late=args.muy_tardios)
    print(f"{es(len(events))} eventos del {args.dia:%d-%m-%Y}; con las repeticiones, {es(len(deliveries))} envíos")
    if args.escribir_verdad:
        path = truth_path(args.dia, args.parche)
        write_truth(events, path)
        print(f"Día verdadero en {path.relative_to(REPO_DIR).as_posix()}")
    if not args.no_recrear:
        from comun.kafka import recreate_topic

        recreate_topic(args.topic, args.particiones)
    seconds = produce(deliveries, args.topic, args.velocidad)
    print(f"Enviados al topic {args.topic} en {es(seconds, 1)} s")


if __name__ == "__main__":
    main()
