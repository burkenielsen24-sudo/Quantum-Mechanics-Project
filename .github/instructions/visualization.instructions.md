---
applyTo: "visualization/**/*.py"
---

# Visualization Module Instructions

This module handles plotting and visualization of quantum states.

## Purpose
Plotting ONLY - NO physics calculations should be in this module.

## Key Functions
- `plot_wavefunction(state, ...)`: Plot single quantum state
- `plot_energy_levels(...)`: Energy level diagram
- `plot_eigenstates(...)`: Multiple eigenstates with potential
- `plot_time_evolution(...)`: Time-dependent wave function
- `compare_wavefunctions(...)`: Compare two or more states

## Integration Pattern
- Accept `QuantumState` objects from simulations
- For eigenstate plots: use raw `x`, `eigenvectors`, `eigenvalues`, `V` arrays
- All plotting functions should use matplotlib

## Requirements
- Keep plotting logic separate from physics calculations
- Use clear labels and titles
- Support customization via kwargs
- Return figure/axes objects for further customization

## Dependencies
- matplotlib for all plotting
- numpy for array operations only (no physics)
