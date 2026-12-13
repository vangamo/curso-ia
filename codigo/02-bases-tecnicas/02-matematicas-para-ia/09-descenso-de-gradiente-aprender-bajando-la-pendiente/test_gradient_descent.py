import numpy as np

from gradient_descent import descend, loss, loss_derivative, numeric_derivative, numeric_gradient

# Tres criaturas inventadas cuyo nivel es exactamente la mitad de su suma
SUMS = np.array([10.0, 20, 30])
LEVELS = np.array([5.0, 10, 15])


def test_loss_is_zero_with_the_right_weight():
    assert loss(0.5, SUMS, LEVELS) == 0
    assert loss(0.3, SUMS, LEVELS) > 0


def test_numeric_derivative_is_close_to_the_exact_one():
    numeric = numeric_derivative(lambda w: loss(w, SUMS, LEVELS), 0.3, h=1e-6)
    assert np.isclose(numeric, loss_derivative(0.3, SUMS, LEVELS), rtol=1e-3)


def test_numeric_gradient_of_a_bowl():
    # f(x, y) = x² + 3y²: el gradiente exacto en (1, 2) es (2, 12)
    gradient = numeric_gradient(lambda p: p[0] ** 2 + 3 * p[1] ** 2, np.array([1.0, 2.0]), h=1e-6)
    assert np.allclose(gradient, [2, 12], rtol=1e-3)


def test_a_small_rate_finds_the_weight():
    final_weight, final_loss = descend(SUMS, LEVELS, learning_rate=0.001, steps=100)[-1]
    assert np.isclose(final_weight, 0.5)
    assert final_loss < 1e-6


def test_a_rate_too_large_diverges():
    history = descend(SUMS, LEVELS, learning_rate=0.01, steps=20)
    assert history[-1][1] > history[0][1] * 1000
