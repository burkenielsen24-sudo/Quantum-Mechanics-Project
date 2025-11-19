"""
Anharmonic oscillator simulation (quartic potential).
"""
import numpy as np
from simulations.base import QuantumSimulation
from quantum_core import QuantumState


class AnharmonicOscillator(QuantumSimulation):
    """
    1D Anharmonic Oscillator: V(x) = (1/2)kx² + λx⁴
    
    A quartic perturbation to the harmonic oscillator, useful for studying
    perturbation theory and non-linear effects.
    """
    
    def __init__(self, k: float = 1.0, lambd: float = 0.1,
                 x_min: float = -5.0, x_max: float = 5.0,
                 N: int = 300, m: float = 1.0, hbar: float = 1.0):
        """
        Initialize anharmonic oscillator.
        
        Args:
            k: Harmonic force constant
            lambd: Anharmonic (quartic) coefficient
            x_min: Minimum position
            x_max: Maximum position
            N: Number of grid points
            m: Particle mass
            hbar: Reduced Planck constant
        """
        super().__init__(x_min, x_max, N, m, hbar)
        self.k = k
        self.lambd = lambd
        self.omega = np.sqrt(k / m)  # Harmonic frequency
    
    def potential(self, x: np.ndarray) -> np.ndarray:
        """
        Anharmonic potential V(x) = (1/2)kx² + λx⁴.
        
        Args:
            x: Position array
            
        Returns:
            Potential energy values
        """
        return 0.5 * self.k * x**2 + self.lambd * x**4
    
    def harmonic_energy(self, n: int) -> float:
        """
        Unperturbed (harmonic) energy for comparison.
        
        Args:
            n: Quantum number
            
        Returns:
            Harmonic oscillator energy
        """
        return self.hbar * self.omega * (n + 0.5)


def main():
    """Run anharmonic oscillator simulation example."""
    # Create anharmonic oscillator
    ao = AnharmonicOscillator(k=1.0, lambd=0.05, x_min=-6, x_max=6, N=400)
    
    # Solve for energy eigenstates
    eigenvalues, _ = ao.solve(n_states=6)
    
    print("Anharmonic Oscillator Simulation")
    print("=" * 50)
    print(f"Grid: {ao.N} points from {ao.x[0]:.2f} to {ao.x[-1]:.2f}")
    print(f"Parameters: k={ao.k}, λ={ao.lambd}, ω={ao.omega:.4f}")
    print("\nEnergy Eigenvalues vs Harmonic Oscillator:")
    print("-" * 50)
    
    for n in range(len(eigenvalues)):
        E_anh = eigenvalues[n]
        E_harm = ao.harmonic_energy(n)
        shift = E_anh - E_harm
        shift_pct = (shift / E_harm) * 100
        print(f"n={n}: E_anh={E_anh:.6f}, E_harm={E_harm:.6f}, "
              f"shift={shift:+.6f} ({shift_pct:+.3f}%)")
    
    # Visualize if matplotlib is available
    try:
        import matplotlib.pyplot as plt
        from visualization import plot_eigenstates
        
        V = ao.potential(ao.x)
        fig = plot_eigenstates(ao.x, ao._eigenvectors, eigenvalues, V, n_states=5)
        
        # Overlay harmonic potential for comparison
        V_harm = 0.5 * ao.k * ao.x**2
        ax = plt.gca()
        V_harm_normalized = V_harm / np.max(np.abs(V_harm)) * np.max(eigenvalues[:5]) * 0.8
        ax.plot(ao.x, V_harm_normalized, 'r--', linewidth=1.5, 
                label='Harmonic (unperturbed)', alpha=0.7)
        ax.legend()
        
        plt.savefig('anharmonic_eigenstates.png', dpi=150, bbox_inches='tight')
        print("\n✓ Visualization saved: anharmonic_eigenstates.png")
        plt.show()
    except ImportError:
        print("\nMatplotlib not available for visualization")


if __name__ == "__main__":
    main()
