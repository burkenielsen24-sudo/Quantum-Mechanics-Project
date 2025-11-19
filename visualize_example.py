"""
Quick visualization example for quantum mechanics simulations.
"""
import matplotlib.pyplot as plt
from simulations import HarmonicOscillator
from visualization import plot_wavefunction, plot_eigenstates

# Create harmonic oscillator
ho = HarmonicOscillator(omega=1.0, x_min=-6, x_max=6, N=300)

# Solve for energy eigenstates
eigenvalues, eigenvectors = ho.solve(n_states=4)

# Get potential
V = ho.potential(ho.x)

# Create visualizations
print("Generating visualizations...")

# 1. Plot first few eigenstates with potential
fig1 = plot_eigenstates(ho.x, eigenvectors, eigenvalues, V, n_states=4)
plt.savefig('eigenstates.png', dpi=150, bbox_inches='tight')
print("✓ Saved: eigenstates.png")

# 2. Plot ground state wavefunction details
ground_state = ho.get_eigenstate(0)
fig2 = plot_wavefunction(ground_state, title="Harmonic Oscillator Ground State (n=0)")
plt.savefig('ground_state.png', dpi=150, bbox_inches='tight')
print("✓ Saved: ground_state.png")

# 3. Plot first excited state
excited_state = ho.get_eigenstate(1)
fig3 = plot_wavefunction(excited_state, title="First Excited State (n=1)")
plt.savefig('excited_state.png', dpi=150, bbox_inches='tight')
print("✓ Saved: excited_state.png")

print("\nVisualization complete! Check the PNG files in the project directory.")
plt.show()
