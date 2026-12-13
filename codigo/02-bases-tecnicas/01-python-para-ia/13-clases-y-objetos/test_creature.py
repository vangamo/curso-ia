from creature import Creature, creature_from_card, load_creatures


def test_methods_use_the_object_data():
    kappa = Creature("kappa", "Kappa", "islas-del-alba", "territorial", 7)
    assert not kappa.is_hostile()
    assert kappa.describe() == "Kappa (islas-del-alba), nivel 7"
    assert kappa.traits == []


def test_creature_from_card():
    card = {
        "id": "hidra",
        "nombre": "Hidra",
        "region": "islas-aureas",
        "tradicion": {"comportamiento": "hostil", "rasgos": ["veneno"]},
        "juego": {"nivel_desafio": 16},
    }
    hydra = creature_from_card(card)
    assert hydra.is_hostile()
    assert hydra.traits == ["veneno"]


def test_load_creatures_reads_the_whole_canon():
    creatures = load_creatures()
    assert len(creatures) == 22
    assert sum(c.is_hostile() for c in creatures) == 10
