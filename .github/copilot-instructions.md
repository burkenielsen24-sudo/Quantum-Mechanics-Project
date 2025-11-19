# Quantum Mechanics Project - AI Coding Agent Instructions

## Project Overview
Python framework for quantum mechanics simulations with wave function calculations, state management, and visualization. Focus on educational simulations of 1D quantum systems (harmonic oscillator, particle in box, etc.).

## Architecture & Component Boundaries

### Core Module Hierarchy
```
quantum_core/     → State management & operators (no simulation logic)
simulations/      → Specific quantum systems (extends quantum_core)
visualization/    → Plotting only (no physics calculations)
utils/           → Pure mathematical helpers (grid operations, inner products)
```

**Key Pattern**: `simulations.base.QuantumSimulation` is the abstract base for all quantum systems. New systems inherit from this and implement `potential(x)` method. See `simulations/harmonic_oscillator.py` for reference implementation.

## Critical Code Conventions

### Wave Function Representation
- **Always use `np.complex128`** for wave function arrays (`psi`)
- **Always normalize** after creating or modifying states: `QuantumState(..., normalize=True)`
- Position grids must be uniform spacing (required for finite difference operators)

### Standard Variable Names (DO NOT DEVIATE)
- `psi`: Wave function array
- `H`: Hamiltonian matrix
- `V`: Potential energy array
- `eigenvalues`, `eigenvectors`: Results from `solve_eigenstates()`
- `prob_density`: Method for |ψ|², never compute manually as `np.abs(psi)**2` in user code

### Operator Construction Rules
1. **All operators MUST be Hermitian** - use `is_hermitian()` to verify
2. After building Hamiltonian: `H = (H + H.conj().T) / 2` to enforce symmetry
3. Use `scipy.linalg.eigh()` for Hermitian eigenproblems (NOT `eig()`)
4. Grid spacing `dx = x[1] - x[0]` is constant throughout framework

## Development Workflow

### Environment Setup (Windows PowerShell)
```powershell
# Virtual environment in .venv/ (already configured)
.\.venv\Scripts\Activate.ps1

# Run simulations as modules
python -m simulations.harmonic_oscillator
python -m simulations.particle_in_box
```

### Running Tests
```bash
pytest tests/                    # All tests
pytest tests/test_state.py -v   # Specific test file
pytest -k "hermitian"            # Tests matching pattern
```

### Adding New Quantum System
1. Create file in `simulations/` (e.g., `double_well.py`)
2. Inherit from `QuantumSimulation` base class
3. Implement `potential(self, x: np.ndarray) -> np.ndarray` method
4. Optionally add `analytical_energy()` for validation
5. Add tests in `tests/test_<system>.py` checking energy convergence
6. Update `simulations/__init__.py` exports

**Example Structure** (see `simulations/particle_in_box.py:9-32`):
```python
class NewSystem(QuantumSimulation):
    def potential(self, x: np.ndarray) -> np.ndarray:
        return 0.5 * x**4  # Your potential here
```

## Testing Philosophy
- **Floating-point comparisons**: Always use `pytest.approx(value, abs=1e-6)`
- **Wave function normalization**: Every test involving states must verify ∫|ψ|²dx = 1
- **Operator tests**: Check Hermiticity first, then eigenvalue/eigenvector properties
- **Analytical validation**: Compare numerical results to known analytical solutions when available (see `test_harmonic_oscillator.py:33-46` for pattern)

## Mathematical Implementation Details

### Finite Difference Operators
- **Second derivative** (kinetic energy): 3-point stencil `[-1, 2, -1] / dx²`
- **First derivative** (momentum): Central difference `[-1, 0, 1] / (2dx)`, anti-Hermitian
- Boundary conditions handled explicitly at grid edges (indices 0 and -1)

### Integration Convention
All integrals use trapezoidal rule approximation: `np.sum(integrand) * dx`

### Time Evolution (see `simulations/base.py:87-111`)
1. Decompose initial state in energy eigenbasis: `c_n = <ψ_n|ψ(0)>`
2. Apply time phases: `c_n(t) = c_n(0) * exp(-iE_n*t/ℏ)`
3. Reconstruct: `ψ(t) = Σ c_n(t) * ψ_n`

## Common Gotchas & Solutions

### Issue: Numerical energies don't match analytical
- **Cause**: Insufficient grid points or range
- **Fix**: Use N≥200 points and potential range covering ≥5 standard deviations

### Issue: Non-normalized eigenstates
- **Solution**: `QuantumState` constructor normalizes by default, but for raw eigenvectors from `scipy`, multiply by `sqrt(dx)` normalization factor

### Issue: Non-Hermitian operator errors
- **Debug**: Check boundary conditions in finite difference matrices (rows 0 and -1)
- **Verify**: Run `is_hermitian(operator)` before `solve_eigenstates()`

## Key Integration Points

### quantum_core ↔ simulations
- `QuantumSimulation.build_hamiltonian()` calls `quantum_core.hamiltonian(x, V, m, hbar)`
- `QuantumSimulation.get_eigenstate(n)` wraps raw eigenvector in `QuantumState` object

### simulations ↔ visualization
- Pass `QuantumState` objects to `plot_wavefunction(state, ...)`
- For eigenstate plots: provide raw `x`, `eigenvectors`, `eigenvalues`, `V` arrays to `plot_eigenstates()`

## File Reference Guide
- `quantum_core/state.py`: Core `QuantumState` class with normalization, expectation values
- `quantum_core/operators.py`: Matrix construction for T, V, H operators
- `simulations/base.py`: Abstract `QuantumSimulation` with `solve()` and `time_evolution()` methods
- `utils/math_helpers.py`: Grid creation, Gaussian packets, inner products, fidelity calculations
- `tests/conftest.py`: Shared pytest fixtures (`simple_grid`, `gaussian_wavefunction`)
