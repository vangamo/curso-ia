"""Generador de los registros de partidas de El Bestiario (Parte III, Módulo 2).

Simula El Bestiario como si fuera un juego en línea: grupos de jugadores que juegan partidas, y en
cada partida se encuentran con criaturas del catálogo. El resultado son registros de eventos, como
los que escribiría el servidor de un juego real, en JSON Lines comprimido con gzip, un fichero por
día:

    registros/fecha=2024-01-01/eventos.jsonl.gz
    registros/fecha=2024-01-02/eventos.jsonl.gz
    ...

Hay tres tipos de evento (campo "tipo_evento"): "inicio_partida", "encuentro" y "fin_partida".

Los datos tienen la forma que necesitan las lecciones que los usan:

- tendencia (cada vez hay más grupos), estacionalidad semanal (se juega más el fin de semana) y anual
  (más en verano y en Navidad), un evento anual y dos caídas del servidor: para las series
  temporales de la Parte IV;
- grupos estables con preferencias por tipos de criatura y por una región: para la recomendación de
  la Parte IV;
- una pequeña fracción de líneas duplicadas o cortadas: para tener que limpiarlas, como en la lección
  03-01-08.

Todo es sintético: los grupos son identificadores inventados ("G000123") que no corresponden a
ninguna persona real.

Es reproducible: con la misma semilla, la misma escala y el mismo catálogo, el contenido de los
registros es idéntico en cualquier equipo. Los ficheros comprimidos pueden diferir en algún byte entre
equipos, porque no todos usan la misma implementación de zlib (Python en Windows usa zlib-ng), pero
al descomprimirlos dan lo mismo.

Uso, desde codigo/:

    uv run python -m comun.partidas                 # escala 1, en proyectos/el-bestiario/datos/registros
    uv run python -m comun.partidas --escala 0.1    # una décima parte de los grupos (unos 4.000)
"""

import argparse
import gzip
import math
import time
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

from comun.formato import es

REPO_DIR = Path(__file__).resolve().parents[2]
CATALOG_PATH = REPO_DIR / "proyectos" / "el-bestiario" / "datos" / "catalogo.parquet"
LOGS_DIR = REPO_DIR / "proyectos" / "el-bestiario" / "datos" / "registros"
EVENTS_DIR = LOGS_DIR.parent / "eventos"  # los eventos limpios en Parquet, que escribe la lección 06

SEED = 42
START = date(2024, 1, 1)
END = date(2026, 12, 31)

# Grupos de jugadores con escala 1. La escala multiplica este número.
GROUPS_PER_SCALE = 40000

# La hora de cada minuto del día, como texto: "00:00:00", "00:01:00"... (el último sobra)
MINUTES = [f"{m // 60:02d}:{m % 60:02d}:00" for m in range(1441)]

# Fracción de líneas que el "servidor" escribe dos veces o deja cortadas
DUPLICATE_RATE = 0.001
TRUNCATED_RATE = 0.0005

# Cuánto se juega cada día de la semana, de lunes a domingo, respecto a la media
WEEKDAY_FACTOR = (0.8, 0.8, 0.85, 0.9, 1.15, 1.7, 1.5)
# Caídas del servidor: ese día casi nadie puede jugar
OUTAGES = {date(2025, 3, 14): 0.1, date(2026, 6, 2): 0.2}
# La Noche de las Ánimas, un evento del juego que se celebra cada año del 31 de octubre al 2 de noviembre
FESTIVAL_DAYS = ((10, 31), (11, 1), (11, 2))
FESTIVAL_FACTOR = 1.6

# Esquema de los eventos, en el formato DDL que entiende Spark (spark.read.schema(EVENT_SCHEMA)).
# Cada tipo de evento usa solo algunos campos; los demás quedan nulos. Leer con un esquema fijo es más
# rápido que dejar que Spark lo deduzca, y una línea cortada da una fila con campos nulos en vez de un
# tipo distinto.
EVENT_SCHEMA = (
    "evento_id STRING, tipo_evento STRING, ts TIMESTAMP, partida_id STRING, grupo_id STRING, "
    "region STRING, jugadores INT, nivel_grupo INT, criatura_id STRING, resultado STRING, rondas INT, "
    "dano_infligido INT, dano_recibido INT, duracion_min INT, encuentros INT, victorias INT"
)


@dataclass(frozen=True)
class Creatures:
    """Las columnas del catálogo que usa el simulador, como arrays de NumPy."""

    ids: np.ndarray  # id de cada criatura
    regions: np.ndarray  # índice de su región en `region_names`
    types: np.ndarray  # índice de su tipo en `type_names`
    challenge: np.ndarray  # nivel de desafío
    region_names: list[str]
    type_names: list[str]


def load_creatures(path: Path = CATALOG_PATH) -> Creatures:
    """Lee el catálogo de criaturas (lección 03-01-14) y se queda con lo que necesita el simulador."""
    catalog = pd.read_parquet(path, columns=["id", "region", "tipo", "nivel_desafio"]).sort_values("id")
    region_names = sorted(catalog["region"].unique())
    type_names = sorted(catalog["tipo"].unique())
    return Creatures(
        ids=catalog["id"].to_numpy(dtype=object),
        regions=catalog["region"].map(region_names.index).to_numpy(),
        types=catalog["tipo"].map(type_names.index).to_numpy(),
        challenge=catalog["nivel_desafio"].to_numpy(dtype=float),
        region_names=region_names,
        type_names=type_names,
    )


def day_factor(day: date) -> float:
    """Cuánto se juega un día respecto a la media: semana, estación, Navidad, evento y caídas."""
    factor = WEEKDAY_FACTOR[day.weekday()]
    # Estacionalidad anual: máximo a mediados de julio, mínimo a mediados de enero
    factor *= 1 + 0.25 * math.cos(2 * math.pi * (day.timetuple().tm_yday - 197) / 365)
    if (day.month == 12 and day.day >= 22) or (day.month == 1 and day.day <= 6):
        factor *= 1.3
    if (day.month, day.day) in FESTIVAL_DAYS:
        factor *= FESTIVAL_FACTOR
    return factor * OUTAGES.get(day, 1.0)


class GameSimulator:
    """Simula las partidas día a día. El estado de cada grupo (su nivel) avanza con las partidas.

    Los grupos se crean siempre para el periodo completo, de START a END, y cada día se simula con su
    propio generador aleatorio, que depende de su distancia a START. Así, un día sale igual se pida
    el rango de fechas que se pida.
    """

    def __init__(
        self,
        creatures: Creatures,
        seed: int = SEED,
        scale: float = 1.0,
        start: date = START,
        end: date = END,
    ):
        self.creatures = creatures
        self.seed = seed
        if start < START:
            raise ValueError(f"La simulación empieza el {START}")
        self.start = start
        self.end = end
        horizon = (END - START).days + 1
        rng = np.random.default_rng([seed, 0])
        n = max(1, round(GROUPS_PER_SCALE * scale))
        self.group_ids = np.array([f"G{i:06d}" for i in range(1, n + 1)], dtype=object)
        # Tendencia: un 30 % de los grupos ya juega el primer día; el resto se da de alta a lo largo
        # del periodo, cada vez más deprisa
        joins = (horizon * rng.power(1.6, n)).astype(int)
        joins[rng.random(n) < 0.3] = 0
        self.join_day = joins
        # Algunos grupos dejan de jugar: cada uno dura de media unos dos años
        self.leave_day = joins + rng.exponential(700, n).astype(int)
        # Partidas al día que juega de media cada grupo (en torno a una por semana)
        self.base_rate = np.clip(rng.gamma(2.0, 0.075, n), 0.01, 0.6)
        self.players = rng.integers(2, 7, n)
        self.favourite_region = rng.integers(0, len(creatures.region_names), n)
        # Preferencias de cada grupo por los tipos de criatura: suman 1
        self.type_preference = rng.dirichlet(np.full(len(creatures.type_names), 0.7), n)
        self.start_level = rng.integers(3, 9, n)
        self.games_played = np.zeros(n, dtype=int)
        # Peso de cada criatura para cada grupo, sin contar la región de la partida
        self.creature_weight = 0.2 + 5 * self.type_preference[:, creatures.types]

    def iter_days(self) -> Iterator[tuple[date, list[str]]]:
        """Devuelve, para cada día, sus eventos como líneas JSON ordenadas por hora, sin errores.

        Los días anteriores a `start` se simulan sin devolverlos, para que el nivel de los grupos sea
        el mismo que en la simulación completa.
        """
        for offset in range((self.end - START).days + 1):
            day = START + timedelta(days=offset)
            lines = self._simulate_day(offset, day)
            if day >= self.start:
                yield day, lines

    def _simulate_day(self, offset: int, day: date) -> list[str]:
        rng = np.random.default_rng([self.seed, 1, offset])
        creatures = self.creatures
        active = (self.join_day <= offset) & (offset < self.leave_day)
        expected = np.where(active, self.base_rate * day_factor(day), 0.0)
        games_per_group = rng.poisson(expected)
        group_index = np.repeat(np.arange(len(self.group_ids)), games_per_group)
        if len(group_index) == 0:
            return []
        games = len(group_index)
        # Una partida empieza antes y dura más el fin de semana, y termina antes de medianoche
        weekend = day.weekday() >= 5
        start_minute = np.clip(rng.normal(17 if weekend else 20, 3.0 if weekend else 1.8, games), 9, 20) * 60
        start_minute = (start_minute + rng.integers(0, 60, games)).astype(int)
        duration = np.clip(rng.normal(110 if weekend else 85, 25, games), 30, 150).astype(int)
        region = np.where(
            rng.random(games) < 0.65,
            self.favourite_region[group_index],
            rng.integers(0, len(creatures.region_names), games),
        )
        # El nivel de un grupo sube una vez cada 12 partidas, hasta 20
        level = np.minimum(20, self.start_level[group_index] + self.games_played[group_index] // 12)
        players = self.players[group_index]
        np.add.at(self.games_played, group_index, 1)

        # Encuentros: de 1 a unos 10 por partida, con criaturas de la región de la partida casi siempre
        encounters_per_game = 1 + rng.poisson(4, games)
        game_of = np.repeat(np.arange(games), encounters_per_game)
        weights = self.creature_weight[group_index[game_of]] * np.where(
            creatures.regions[None, :] == region[game_of][:, None], 4.0, 0.4
        )
        cumulative = np.cumsum(weights, axis=1)
        draw = rng.random(len(game_of)) * cumulative[:, -1]
        creature = (cumulative < draw[:, None]).sum(axis=1)
        challenge = creatures.challenge[creature]
        # Gana con más probabilidad el grupo de más nivel y con más jugadores
        strength = level[game_of] + 0.6 * (players[game_of] - 4)
        p_win = 1 / (1 + np.exp(-(strength - challenge) / 1.8))
        roll = rng.random(len(game_of))
        result = np.where(roll < p_win, "victoria", np.where(roll < p_win + 0.15 * (1 - p_win), "huida", "derrota"))
        rounds = 1 + rng.poisson(2 + challenge / 5)
        damage_dealt = rng.poisson(rounds * 6)
        damage_taken = rng.poisson(rounds * (2 + challenge / 3))
        # Cada encuentro en un momento de la partida, en orden: posiciones al azar, ordenadas dentro
        # de cada partida (game_of ya está ordenado, así que basta con ordenar por partida y posición)
        position = rng.random(len(game_of))
        position = position[np.lexsort((position, game_of))]
        encounter_minute = start_minute[game_of] + 1 + (position * (duration[game_of] - 2)).astype(int)
        first_encounter = np.concatenate(([0], np.cumsum(encounters_per_game)[:-1]))
        encounter_number = np.arange(len(game_of)) - first_encounter[game_of] + 1
        won = np.bincount(game_of, weights=result == "victoria", minlength=games).astype(int)
        return self._to_json_lines(
            day, group_index, region, players, level, start_minute, duration, encounters_per_game, won,
            game_of, encounter_number, encounter_minute, creature, result, rounds, damage_dealt, damage_taken,
        )

    def _to_json_lines(
        self, day, group_index, region, players, level, start_minute, duration, encounters_per_game, won,
        game_of, encounter_number, encounter_minute, creature, result, rounds, damage_dealt, damage_taken,
    ) -> list[str]:
        """Escribe cada evento como una línea JSON y los ordena por hora.

        Se escriben a mano, con cadenas de formato, porque es mucho más rápido que pasar por pandas,
        y todos los valores son números o textos sin comillas ni caracteres especiales.
        """
        prefix = f"{day:%Y-%m-%d}T"
        ts = [prefix + m for m in MINUTES]
        game_ids = [f"P{day:%Y%m%d}-{i:05d}" for i in range(1, len(group_index) + 1)]
        groups = self.group_ids[group_index].tolist()
        regions = [self.creatures.region_names[r] for r in region.tolist()]
        starts = [
            f'{{"evento_id":"{g}-00","tipo_evento":"inicio_partida","ts":"{ts[m]}","partida_id":"{g}",'
            f'"grupo_id":"{grp}","region":"{reg}","jugadores":{pl},"nivel_grupo":{lv}}}'
            for g, m, grp, reg, pl, lv in zip(game_ids, start_minute.tolist(), groups, regions, players.tolist(), level.tolist())
        ]
        ends = [
            f'{{"evento_id":"{g}-99","tipo_evento":"fin_partida","ts":"{ts[m]}","partida_id":"{g}",'
            f'"grupo_id":"{grp}","region":"{reg}","duracion_min":{d},"encuentros":{k},"victorias":{w}}}'
            for g, m, grp, reg, d, k, w in zip(
                game_ids, (start_minute + duration).tolist(), groups, regions, duration.tolist(),
                encounters_per_game.tolist(), won.tolist(),
            )
        ]
        creature_ids = self.creatures.ids
        meetings = [
            f'{{"evento_id":"{game_ids[i]}-{n:02d}","tipo_evento":"encuentro","ts":"{ts[m]}",'
            f'"partida_id":"{game_ids[i]}","grupo_id":"{groups[i]}","region":"{regions[i]}",'
            f'"criatura_id":"{creature_ids[c]}","resultado":"{res}","rondas":{ro},'
            f'"dano_infligido":{di},"dano_recibido":{dr}}}'
            for i, n, m, c, res, ro, di, dr in zip(
                game_of.tolist(), encounter_number.tolist(), encounter_minute.tolist(), creature.tolist(),
                result.tolist(), rounds.tolist(), damage_dealt.tolist(), damage_taken.tolist(),
            )
        ]
        lines = starts + meetings + ends
        # Orden: por hora; a la misma hora, inicio, encuentros y fin; y después por partida y encuentro
        games = len(game_ids)
        minute = np.concatenate((start_minute, encounter_minute, start_minute + duration))
        kind = np.concatenate((np.zeros(games), np.ones(len(game_of)), np.full(games, 2)))
        game = np.concatenate((np.arange(games), game_of, np.arange(games)))
        number = np.concatenate((np.zeros(games), encounter_number, np.full(games, 99)))
        order = np.lexsort((number, game, kind, minute))
        return [lines[i] for i in order.tolist()]


def add_log_errors(lines: list[str], seed: int, day_offset: int) -> list[str]:
    """Duplica algunas líneas y corta otras, como haría un servidor con fallos. Es reproducible."""
    rng = np.random.default_rng([seed, 2, day_offset])
    roll = rng.random(len(lines))
    out = []
    for line, r in zip(lines, roll):
        if r < TRUNCATED_RATE:
            out.append(line[: len(line) // 2])
        else:
            out.append(line)
            if r < TRUNCATED_RATE + DUPLICATE_RATE:
                out.append(line)
    return out


def write_logs(
    out_dir: Path = LOGS_DIR,
    seed: int = SEED,
    scale: float = 1.0,
    start: date = START,
    end: date = END,
    creatures: Creatures | None = None,
) -> int:
    """Escribe un fichero por día en out_dir/fecha=AAAA-MM-DD/eventos.jsonl.gz. Devuelve las líneas."""
    simulator = GameSimulator(creatures or load_creatures(), seed=seed, scale=scale, start=start, end=end)
    total = 0
    for day, lines in simulator.iter_days():
        lines = add_log_errors(lines, seed, (day - START).days)
        folder = out_dir / f"fecha={day:%Y-%m-%d}"
        folder.mkdir(parents=True, exist_ok=True)
        data = ("\n".join(lines) + "\n").encode("utf-8") if lines else b""
        # Sin fecha ni nombre en la cabecera de gzip: así, en el mismo equipo, el fichero sale siempre igual
        with open(folder / "eventos.jsonl.gz", "wb") as raw, gzip.GzipFile(
            filename="", mode="wb", fileobj=raw, mtime=0, compresslevel=6
        ) as gz:
            gz.write(data)
        total += len(lines)
    return total


def main() -> None:
    parser = argparse.ArgumentParser(description="Genera los registros de partidas de El Bestiario.")
    parser.add_argument("--escala", type=float, default=1.0, help="multiplica el número de grupos (1 por defecto)")
    parser.add_argument("--semilla", type=int, default=SEED)
    parser.add_argument("--salida", type=Path, default=LOGS_DIR, help="carpeta de los registros")
    parser.add_argument("--desde", type=date.fromisoformat, default=START)
    parser.add_argument("--hasta", type=date.fromisoformat, default=END)
    args = parser.parse_args()
    began = time.perf_counter()
    lines = write_logs(args.salida, args.semilla, args.escala, args.desde, args.hasta)
    size = sum(f.stat().st_size for f in args.salida.rglob("*.jsonl.gz"))
    print(f"{es(lines)} líneas en {args.salida}")
    print(f"{es(size / 1e6)} MB comprimidos, en {es(time.perf_counter() - began)} s")


if __name__ == "__main__":
    main()
