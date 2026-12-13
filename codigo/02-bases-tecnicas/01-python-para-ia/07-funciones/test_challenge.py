from challenge import clamp, estimate_challenge_level

HYDRA_GAME = {"fuerza": 9, "agilidad": 4, "astucia": 3, "resistencia": 10, "magia": 5}


def test_hydra_matches_the_formula():
    traits = ["varias-cabezas", "regeneracion", "veneno"]
    assert estimate_challenge_level(HYDRA_GAME, "enorme", traits, "hostil") == 15


def test_harmless_small_creature():
    game = {"fuerza": 1, "agilidad": 3, "astucia": 2, "resistencia": 1, "magia": 1}
    # 8 * 0,3 = 2,4; pequeño resta 1; sin rasgos peligrosos ni hostilidad: round(1,4) = 1
    assert estimate_challenge_level(game, "pequeno", ["vuelo"], "travieso") == 1


def test_clamp_keeps_level_between_1_and_20():
    assert clamp(-3) == 1
    assert clamp(25) == 20
    assert clamp(7) == 7
