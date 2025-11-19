"""
Double-well potential simulation.
"""
import numpy as np
from simulations.base import QuantumSimulation
from quantum_core import QuantumState


class DoubleWell(QuantumSimulation):
    """
    1D Double-Well Potential: V(x) = λ(x² - a²)²
    
    This potential has two minima separated by a barrier, leading to
    tunneling phenomena and energy level splitting.
    """
    
    def __init__(self, lambd: float = 0.1, a: float = 2.0, 
                 x_min: float = -5.0, x_max: float = 5.0,
                 N: int = 300, m: float = 1.0, hbar: float = 1.0):
        """
        Initialize double-well potential.
        
        Args:
            lambd: Potential strength parameter
            a: Well separation parameter (minima at ±a)
            x_min: Minimum position
            x_max: Maximum position
            N: Number of grid points
            m: Particle mass
            hbar: Reduced Planck constant
        """
        super().__init__(x_min, x_max, N, m, hbar)
        self.lambd = lambd
        self.a = a
    
    def potential(self, x: np.ndarray) -> np.ndarray:
        """
        Double-well potential V(x) = λ(x² - a²)².
        
        Args:
            x: Position array
            
        Returns:
            Potential energy values
        """
        return self.lambd * (x**2 - self.a**2)**2
    
    def barrier_height(self) -> float:
        """
        Calculate the barrier height at x=0.
        
        Returns:
            Barrier height energy
        """
        return self.lambd * self.a**4
    
    def well_minima(self) -> tuple:
        """
        Return the positions of the potential minima.
        
        Returns:
            Tuple of (left minimum, right minimum)
        """
        return (-self.a, self.a)


def main():
    """Run double-well potential simulation example."""
    # Create double-well potential
    dw = DoubleWell(lambd=0.1, a=2.0, x_min=-6, x_max=6, N=400)
    
    # Solve for energy eigenstates
    eigenvalues, _ = dw.solve(n_states=8)
    
    print("Double-Well Potential Simulation")
    print("=" * 50)
    print(f"Grid: {dw.N} points from {dw.x[0]:.2f} to {dw.x[-1]:.2f}")
    print(f"Parameters: λ={dw.lambd}, a={dw.a}")
    print(f"Barrier height: {dw.barrier_height():.4f}")
    print(f"Well minima at: x = {dw.well_minima()}")
    print("\nEnergy Eigenvalues:")
    print("-" * 50)
    
    # Display energies and note splitting patterns
    for i in range(len(eigenvalues)):
        print(f"n={i}: E={eigenvalues[i]:.6f}")
        
        # Check for near-degenerate pairs (tunneling splitting)
        if i > 0 and i % 2 == 1:
            splitting = eigenvalues[i] - eigenvalues[i-1]
            print(f"      Tunneling splitting Δ{i-1},{i} = {splitting:.8f}")
    
    # Visualize if matplotlib is available
    try:
        import matplotlib.pyplot as plt
        from visualization import plot_eigenstates
        
        V = dw.potential(dw.x)
        fig = plot_eigenstates(dw.x, dw._eigenvectors, eigenvalues, V, n_states=6)
        plt.savefig('double_well_eigenstates.png', dpi=150, bbox_inches='tight')
        print("\n✓ Visualization saved: double_well_eigenstates.png")
        plt.show()
    except ImportError:
        print("\nMatplotlib not available for visualization")


if __name__ == "__main__":
    main()
