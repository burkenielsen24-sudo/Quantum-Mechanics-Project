---
applyTo: "quantum_core/**/*.py"
---

# Quantum Core Module Instructions

This module contains the fundamental quantum mechanics engine components.

## Purpose
Core quantum state management and operator implementations. NO simulation logic should be in this module.

## Key Files
- `state.py`: QuantumState class with normalization and expectation values
- `operators.py`: Position, momentum, kinetic energy, potential, and Hamiltonian operators

## Critical Rules
1. **Always use `np.complex128`** for wave function arrays
2. **All operators MUST be Hermitian** - verify with `is_hermitian()`
3. **After building Hamiltonian**: `H = (H + H.conj().T) / 2` to enforce symmetry
4. **Use `scipy.linalg.eigh()`** for Hermitian eigenproblems (NOT `eig()`)
5. **Grid spacing** `dx` must be constant throughout

## Standard Variable Names (DO NOT CHANGE)
- `psi`: Wave function array
- `H`: Hamiltonian matrix
- `V`: Potential energy array
- `eigenvalues`, `eigenvectors`: Results from `solve_eigenstates()`

## Testing Requirements
- All operators must pass Hermiticity checks
- Use `pytest.approx(value, abs=1e-6)` for floating-point comparisons
- Verify wave function normalization: ∫|ψ|²dx = 1
