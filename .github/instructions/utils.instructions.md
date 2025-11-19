---
applyTo: "utils/**/*.py"
---

# Utilities Module Instructions

This module contains pure mathematical helper functions.

## Purpose
Mathematical operations that support quantum mechanics calculations but don't contain quantum-specific logic.

## Key Functions
- `create_grid(x_min, x_max, N)`: Create uniform position grid
- `gaussian_wavepacket(...)`: Generate Gaussian wave packet
- `normalize_wavefunction(...)`: Normalize arbitrary wave function
- `inner_product(psi1, psi2, dx)`: Compute ⟨ψ₁|ψ₂⟩
- `numerical_derivative(...)`: Compute derivatives using finite differences
- `commutator(...)`: Compute [A, B] = AB - BA
- `uncertainty(...)`: Compute standard deviation
- `fidelity(...)`: Compute state overlap fidelity

## Design Principles
- Pure functions with no side effects
- No quantum-specific classes or state management
- All functions should accept numpy arrays
- Return numpy arrays or scalars

## Integration Convention
- All integrals use trapezoidal rule: `np.sum(integrand) * dx`
- Grid spacing `dx = x[1] - x[0]` assumed constant
- Complex arrays use `np.complex128` dtype

## Requirements
- Functions should be well-documented with clear parameter descriptions
- Include units in docstrings when applicable
- Validate input array shapes and types
- Use numpy operations for efficiency
