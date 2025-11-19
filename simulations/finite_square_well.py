"""
Finite square well potential simulation.
"""
import numpy as np
from simulations.base import QuantumSimulation
from quantum_core import QuantumState


class FiniteSquareWell(QuantumSimulation):
    """
    1D Finite Square Well: V(x) = 0 for |x| < a, V₀ for |x| ≥ a
    
    Unlike the infinite square well, this potential has a finite number
    of bound states and allows for tunneling into classically forbidden regions.
    """
    
    def __init__(self, V0: float = 10.0, a: float = 1.0,
                 x_min: float = -5.0, x_max: float = 5.0,
                 N: int = 300, m: float = 1.0, hbar: float = 1.0):
        """
        Initialize finite square well.
        
        Args:
            V0: Well depth (potential height outside well)
            a: Half-width of the well
            x_min: Minimum position
            x_max: Maximum position
            N: Number of grid points
            m: Particle mass
            hbar: Reduced Planck constant
        """
        super().__init__(x_min, x_max, N, m, hbar)
        self.V0 = V0
        self.a = a
    
    def potential(self, x: np.ndarray) -> np.ndarray:
        """
        Finite square well potential.
        
        Args:
            x: Position array
            
        Returns:
            Potential energy values
        """
        V = np.zeros_like(x)
        V[np.abs(x) >= self.a] = self.V0
        return V
    
    def num_bound_states_estimate(self) -> int:
        """
        Estimate the number of bound states using √(2mV₀a²/ℏ²)/π.
        
        Returns:
            Estimated number of bound states
        """
        dimensionless_depth = np.sqrt(2 * self.m * self.V0 * self.a**2 / self.hbar**2)
        n_states = int(dimensionless_depth / np.pi) + 1
        return n_states
    
    def analytical_energy_bounds(self) -> tuple:
        """
        Return the energy bounds for bound states.
        
        Returns:
            Tuple of (minimum energy, maximum energy)
        """
        return (0.0, self.V0)


def main():
    """Run finite square well simulation example."""
    # Create finite square well
    fsw = FiniteSquareWell(V0=20.0, a=1.0, x_min=-8, x_max=8, N=400)
    
    # Estimate number of bound states
    n_estimate = fsw.num_bound_states_estimate()
    
    # Solve for eigenstates (include some unbound states)
    n_solve = min(n_estimate + 3, 12)
    eigenvalues, _ = fsw.solve(n_states=n_solve)
    
    print("Finite Square Well Simulation")
    print("=" * 50)
    print(f"Grid: {fsw.N} points from {fsw.x[0]:.2f} to {fsw.x[-1]:.2f}")
    print(f"Parameters: V₀={fsw.V0}, a={fsw.a} (well width: {2*fsw.a})")
    print(f"Estimated bound states: {n_estimate}")
    print(f"Energy bounds: {fsw.analytical_energy_bounds()}")
    print("\nEnergy Eigenvalues:")
    print("-" * 50)
    
    # Classify states as bound or unbound
    bound_count = 0
    for i in range(len(eigenvalues)):
        E = eigenvalues[i]
        state_type = "BOUND" if E < fsw.V0 else "UNBOUND"
        print(f"n={i}: E={E:.6f} ({state_type})")
        if E < fsw.V0:
            bound_count += 1
    
    print(f"\nActual bound states found: {bound_count}")
    
    # Visualize if matplotlib is available
    try:
        import matplotlib.pyplot as plt
        from visualization import plot_eigenstates
        
        V = fsw.potential(fsw.x)
        
        # Only plot bound states
        n_plot = min(bound_count, 6)
        fig = plot_eigenstates(fsw.x, fsw._eigenvectors, eigenvalues, V, n_states=n_plot)
        plt.savefig('finite_well_eigenstates.png', dpi=150, bbox_inches='tight')
        print("\n✓ Visualization saved: finite_well_eigenstates.png")
        plt.show()
    except ImportError:
        print("\nMatplotlib not available for visualization")


if __name__ == "__main__":
    main()
