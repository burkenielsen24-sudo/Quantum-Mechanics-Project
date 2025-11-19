# Quantum Mechanics Project

A Python-based quantum mechanics simulation and calculation framework for wave functions, quantum state management, and visualization.

## Features

- **Quantum State Management**: Robust `QuantumState` class with wave function normalization and operations
- **Quantum Operators**: Implementation of position, momentum, kinetic energy, and potential operators
- **Simulations**: Ready-to-use simulations for:
  - Quantum Harmonic Oscillator
  - Particle in a Box
  - Custom quantum systems via extensible base class
- **Visualization**: Plotting tools for wave functions, probability densities, energy levels, and time evolution
- **Utilities**: Mathematical helpers for quantum calculations

## Project Structure

```text
quantum-mechanics-project/
├── quantum_core/           # Core quantum mechanics engine
│   ├── state.py           # QuantumState class
│   ├── operators.py       # Quantum operators and Hamiltonians
│   └── __init__.py
├── simulations/           # Quantum system simulations
│   ├── base.py           # Abstract base simulation class
│   ├── harmonic_oscillator.py
│   ├── particle_in_box.py
│   └── __init__.py
├── visualization/         # Plotting and visualization tools
│   ├── plots.py
│   └── __init__.py
├── utils/                # Utility functions
│   ├── math_helpers.py
│   └── __init__.py
├── tests/                # Unit tests
│   ├── test_state.py
│   ├── test_operators.py
│   ├── test_harmonic_oscillator.py
│   └── conftest.py
└── requirements.txt
```

## Installation

1. **Clone or download this project**

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

## Quick Start

**Harmonic Oscillator Example:**

**Harmonic Oscillator Example:**

```bash
python -m simulations.harmonic_oscillator
```

**Particle in a Box Example:**

```bash
python -m simulations.particle_in_box
```

### Using the Framework in Code

```python
import numpy as np
from quantum_core import QuantumState, hamiltonian, solve_eigenstates
from simulations import HarmonicOscillator
from visualization import plot_wavefunction, plot_eigenstates

# Create a harmonic oscillator simulation
ho = HarmonicOscillator(omega=1.0, x_min=-6, x_max=6, N=300)

# Solve for energy eigenstates
eigenvalues, eigenvectors = ho.solve(n_states=5)

# Get a specific eigenstate
ground_state = ho.get_eigenstate(0)

# Visualize
import matplotlib.pyplot as plt
plot_wavefunction(ground_state, title="Harmonic Oscillator Ground State")
plt.show()

# Plot potential and eigenstates
V = ho.potential(ho.x)
plot_eigenstates(ho.x, eigenvectors, eigenvalues, V, n_states=4)
plt.show()
```

## Running Tests

Run all tests:

```bash
pytest tests/
```

Run tests with verbose output:

```bash
pytest tests/ -v
```

Run specific test file:

```bash
pytest tests/test_state.py
```

## Key Concepts

### Quantum State Representation

- Wave functions stored as NumPy complex arrays (`np.complex128`)
- Automatic normalization ensures ∫|ψ|²dx = 1
- Position space representation on uniform grids

### Operator Conventions

- `psi`: Wave function
- `H`: Hamiltonian operator
- `eigenvalues`, `eigenvectors`: Spectral decomposition results
- `prob_density`: Probability density |ψ|²

### Mathematical Operations

- Uses `scipy.linalg` for linear algebra (eigenvalue problems)
- Finite difference methods for spatial derivatives
- Hermiticity checks ensure physical operators

## Creating Custom Simulations

Extend the `QuantumSimulation` base class:

```python
from simulations.base import QuantumSimulation
import numpy as np

class MyCustomPotential(QuantumSimulation):
    def potential(self, x: np.ndarray) -> np.ndarray:
        """Define your potential energy function."""
        return x**4 - 2*x**2  # Example: double-well potential
        
# Use it
sim = MyCustomPotential(x_min=-3, x_max=3, N=200)
eigenvalues, eigenvectors = sim.solve(n_states=5)
```

## Dependencies

- **numpy** (≥1.24.0): Array operations and linear algebra
- **scipy** (≥1.10.0): Advanced scientific computing
- **matplotlib** (≥3.7.0): Visualization
- **pytest** (≥7.4.0): Testing framework

## Physical Units

By default, the framework uses natural units where ℏ = 1, m = 1. You can specify custom values:

```python
ho = HarmonicOscillator(omega=1.0, m=2.0, hbar=1.054571817e-34)
```

## Contributing

When adding new features:

1. Follow existing code patterns (see `.github/copilot-instructions.md`)
2. Add unit tests in `tests/` directory
3. Use `pytest.approx` for floating-point comparisons
4. Ensure all operators are Hermitian
5. Normalize wave functions after operations

## License

Educational and research use.
