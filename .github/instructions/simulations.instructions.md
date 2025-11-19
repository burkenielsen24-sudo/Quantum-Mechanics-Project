---
applyTo: "simulations/**/*.py"
---

# Simulations Module Instructions

This module contains specific quantum system implementations.

## Purpose
Implement specific quantum systems (harmonic oscillator, particle in box, etc.) by extending the base class.

## Architecture Pattern
All quantum systems inherit from `simulations.base.QuantumSimulation` and implement:
```python
def potential(self, x: np.ndarray) -> np.ndarray:
    """Define your potential energy function."""
    return ...  # Your potential here
```

## Key Integration Points
- `build_hamiltonian()` calls `quantum_core.hamiltonian(x, V, m, hbar)`
- `get_eigenstate(n)` wraps raw eigenvector in `QuantumState` object
- Pass `QuantumState` objects to visualization functions

## Adding New Systems
1. Create file in `simulations/` (e.g., `double_well.py`)
2. Inherit from `QuantumSimulation`
3. Implement `potential(self, x: np.ndarray) -> np.ndarray`
4. Optionally add `analytical_energy()` for validation
5. Add tests in `tests/test_<system>.py`
6. Update `simulations/__init__.py` exports

## Testing Requirements
- Test energy convergence with analytical solutions when available
- Verify eigenstate orthogonality
- Check wave function normalization
- Use N≥200 grid points for accurate results
- Potential range should cover ≥5 standard deviations

## Example Reference
See `simulations/harmonic_oscillator.py` for the reference implementation pattern.
