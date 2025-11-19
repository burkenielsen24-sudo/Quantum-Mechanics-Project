---
applyTo: "tests/**/*.py"
---

# Tests Module Instructions

This module contains unit tests for the quantum mechanics framework.

## Testing Philosophy
- **Floating-point comparisons**: Always use `pytest.approx(value, abs=1e-6)`
- **Wave function normalization**: Every test involving states must verify ∫|ψ|²dx = 1
- **Operator tests**: Check Hermiticity first, then eigenvalue/eigenvector properties
- **Analytical validation**: Compare numerical results to known analytical solutions when available

## Test Structure
- Use fixtures from `conftest.py` for common test data
- One test file per module (e.g., `test_state.py`, `test_operators.py`)
- One test file per simulation (e.g., `test_harmonic_oscillator.py`)

## Common Fixtures (from conftest.py)
- `simple_grid`: Standard position grid for tests
- `gaussian_wavefunction`: Normalized Gaussian wave packet

## Test Patterns

### Testing Numerical vs Analytical Results
```python
def test_energy_comparison():
    numerical_energy = sim.solve(n_states=1)[0][0]
    analytical_energy = sim.analytical_energy(n=0)
    assert numerical_energy == pytest.approx(analytical_energy, abs=1e-6)
```

### Testing Normalization
```python
def test_normalization():
    state = QuantumState(x, psi, normalize=True)
    prob_density = state.prob_density()
    norm = np.sum(prob_density) * state.dx
    assert norm == pytest.approx(1.0, abs=1e-10)
```

### Testing Hermiticity
```python
def test_hermiticity():
    operator = kinetic_energy_operator(x, m, hbar)
    assert is_hermitian(operator)
```

## Requirements
- All tests must be independent and reproducible
- Use appropriate grid resolution (N≥200) for convergence
- Clean up any temporary files or state after tests
