"""Las características de cada grupo de jugadores, calculadas evento a evento (Parte III, Módulo 3).

Una característica (feature) es un dato de un grupo que usa un modelo; aquí, el recomendador de
criaturas de la Parte IV. Se calculan igual sobre un flujo, mientras llegan los eventos (práctica
03-03-12), que por lotes, sobre el día entero: la misma clase, con los eventos en otro orden.

Para cada grupo:

- encuentros, victorias, derrotas y huidas del día;
- racha actual de victorias y de derrotas (encuentros seguidos con ese resultado, hasta el último);
- encuentros en la última hora de juego, contada desde su último evento;
- última criatura, última región y hora de su último evento.

El resultado no depende del orden en que lleguen los eventos, siempre que ninguno llegue más tarde
que el margen, ni de que alguno llegue dos veces:

- los recuentos y "lo último" son sumas y máximos, que dan igual en cualquier orden;
- la racha sí depende del orden: los encuentros se guardan como pendientes y solo se suman a la racha,
  en orden, cuando la marca de agua los deja atrás. Un evento más antiguo que la marca de agua llega
  demasiado tarde y se descarta;
- la marca de agua se lleva por partición: la hora más alta vista en cada una, menos el margen. La del
  flujo es la más baja, la de la partición que va más atrasada. Si un consumidor lee un atraso, Kafka le
  entrega las particiones por tandas, y con una sola marca de agua para todas descartaría como tardíos
  los eventos de las particiones que aún no ha leído;
- los repetidos se reconocen por su evento_id.
"""

import bisect
from dataclasses import dataclass, field

from comun.flujo import LATE_MARGIN_MIN, minute_of

# Lo que devuelve add() para cada evento
NEW, REPEATED, LATE = "nuevo", "repetido", "tardio"


def event_key(event: dict) -> tuple[int, str]:
    """El orden de los eventos: por minuto y, en el mismo minuto, por evento_id."""
    return minute_of(event), event["evento_id"]


@dataclass
class GroupState:
    """Lo que se guarda de cada grupo: lo mínimo para calcular sus características."""

    encounters: int = 0
    results: dict = field(default_factory=lambda: {"victoria": 0, "derrota": 0, "huida": 0})
    # Racha de los encuentros ya consolidados: resultado y longitud
    streak: tuple[str | None, int] = (None, 0)
    # Encuentros aún no consolidados, ordenados: (minuto, evento_id, resultado)
    pending: list = field(default_factory=list)
    # Minutos de los encuentros recientes, para contar los de la última hora
    recent: list = field(default_factory=list)
    last_event: tuple = (-1, "")  # clave del último evento
    last_region: str | None = None
    last_ts: str | None = None
    last_encounter: tuple = (-1, "")
    last_creature: str | None = None


def extend_streak(streak: tuple[str | None, int], result: str) -> tuple[str | None, int]:
    kind, length = streak
    return (result, length + 1) if result == kind else (result, 1)


class FeatureCalculator:
    """Calcula las características de los grupos a medida que llegan los eventos."""

    def __init__(self, margin: float = LATE_MARGIN_MIN, partitions: int = 1):
        self.margin = margin
        self.partitions = partitions
        self.groups: dict[str, GroupState] = {}
        self.max_by_partition: dict[int, int] = {}
        self.seen: dict[str, int] = {}  # evento_id -> minuto, de los eventos que aún pueden repetirse
        self.counts = {NEW: 0, REPEATED: 0, LATE: 0}

    @property
    def watermark(self) -> float:
        """Los eventos anteriores a este minuto ya no se esperan: si llegan, se descartan.

        Hasta que no ha llegado algo de todas las particiones, no se descarta nada.
        """
        if len(self.max_by_partition) < self.partitions:
            return float("-inf")
        return min(self.max_by_partition.values()) - self.margin

    def add(self, event: dict, partition: int = 0) -> str:
        """Procesa un evento llegado de una partición y dice si era nuevo, repetido o demasiado tardío."""
        key = event_key(event)
        minute, event_id = key
        if event_id in self.seen:
            status = REPEATED
        elif minute < self.watermark:
            status = LATE
        else:
            status = NEW
            self.seen[event_id] = minute
            self._apply(event, key)
            if minute > self.max_by_partition.get(partition, float("-inf")):
                before = self.watermark
                self.max_by_partition[partition] = minute
                if self.watermark > before:
                    self._settle()
        self.counts[status] += 1
        return status

    def _apply(self, event: dict, key: tuple[int, str]) -> None:
        state = self.groups.setdefault(event["grupo_id"], GroupState())
        if key > state.last_event:
            state.last_event, state.last_region, state.last_ts = key, event["region"], event["ts"]
        if event["tipo_evento"] != "encuentro":
            return
        state.encounters += 1
        state.results[event["resultado"]] += 1
        if key > state.last_encounter:
            state.last_encounter, state.last_creature = key, event["criatura_id"]
        bisect.insort(state.pending, (*key, event["resultado"]))
        bisect.insort(state.recent, key[0])

    def _settle(self) -> None:
        """Suma a la racha los encuentros que la marca de agua deja atrás y olvida lo que sobra."""
        watermark = self.watermark
        for state in self.groups.values():
            done = 0
            while done < len(state.pending) and state.pending[done][0] < watermark:
                state.streak = extend_streak(state.streak, state.pending[done][2])
                done += 1
            if done:
                del state.pending[:done]
            # Para la última hora solo hacen falta los encuentros de los últimos 60 minutos del grupo
            cut = bisect.bisect_right(state.recent, state.last_event[0] - 60)
            if cut:
                del state.recent[:cut]
        # Un repetido llega, como mucho, dentro del margen: los anteriores ya no hace falta recordarlos
        self.seen = {k: m for k, m in self.seen.items() if m >= watermark}

    def features(self, group_id: str) -> dict:
        state = self.groups[group_id]
        streak = state.streak
        for _, _, result in state.pending:
            streak = extend_streak(streak, result)
        kind, length = streak
        last = state.last_event[0]
        return {
            "grupo_id": group_id,
            "encuentros": state.encounters,
            "victorias": state.results["victoria"],
            "derrotas": state.results["derrota"],
            "huidas": state.results["huida"],
            "racha_victorias": length if kind == "victoria" else 0,
            "racha_derrotas": length if kind == "derrota" else 0,
            "encuentros_ultima_hora": sum(1 for m in state.recent if m > last - 60),
            "ultima_criatura": state.last_creature,
            "ultima_region": state.last_region,
            "ultimo_ts": state.last_ts,
        }

    def all_features(self) -> dict[str, dict]:
        return {group: self.features(group) for group in sorted(self.groups)}


def batch_features(events: list[dict]) -> dict[str, dict]:
    """Las mismas características, por lotes: el día entero, en orden."""
    calculator = FeatureCalculator()
    for event in sorted(events, key=event_key):
        calculator.add(event)
    return calculator.all_features()
