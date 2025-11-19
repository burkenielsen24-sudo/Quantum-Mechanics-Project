"""
Particle in a box simulation.
"""
import numpy as np
from simulations.base import QuantumSimulation
from quantum_core import QuantumState


class ParticleInBox(QuantumSimulation):
    """
    1D Particle in a Box (Infinite Square Well): V(x) = 0 inside, ∞ outside
    """
    
    def __init__(self, L: float = 1.0, N: int = 200, m: float = 1.0, hbar: float = 1.0):
        """
        Initialize particle in a box.
        
        Args:
            L: Box width
            N: Number of grid points
            m: Particle mass
            hbar: Reduced Planck constant
        """
        # Box from 0 to L
        super().__init__(0, L, N, m, hbar)
        self.L = L
    
    def potential(self, x: np.ndarray) -> np.ndarray:
        """
        Infinite square well potential (approximated with large values at boundaries).
        
        Args:
            x: Position array
            
        Returns:
            Potential energy values
        """
        V = np.zeros_like(x)
        # Set very high potential at boundaries
        V[0] = 1e10
        V[-1] = 1e10
        return V
    
    def analytical_energy(self, n: int) -> float:
        """
        Analytical energy eigenvalue: E_n = (n²π²ℏ²)/(2mL²).
        
        Args:
            n: Quantum number (1-based for this system)
            
        Returns:
            Energy eigenvalue
        """
        return (n**2 * np.pi**2 * self.hbar**2) / (2 * self.m * self.L**2)
    
    def analytical_wavefunction(self, n: int) -> QuantumState:
        """
        Analytical wavefunction: ψ_n(x) = √(2/L) sin(nπx/L).
        
        Args:
            n: Quantum number (1-based for this system)
            
        Returns:
            Analytical quantum state
        """
        psi = np.sqrt(2 / self.L) * np.sin(n * np.pi * self.x / self.L)
        return QuantumState(psi, self.x, normalize=False)


def main():
    """Run particle in box simulation example."""
    # Create particle in a box
    pib = ParticleInBox(L=1.0, N=300)
    
    # Solve for energy eigenstates
    eigenvalues, _ = pib.solve(n_states=5)
    
    print("Particle in a Box Simulation")
    print("=" * 50)
    print(f"Grid: {pib.N} points from {pib.x[0]:.2f} to {pib.x[-1]:.2f}")
    print(f"Box width: L={pib.L}")
    print(f"Parameters: m={pib.m}, ℏ={pib.hbar}")
    print("\nEnergy Eigenvalues:")
    print("-" * 50)
    
    for i in range(len(eigenvalues)):
        n = i + 1  # Quantum number starts at 1 for this system
        numerical = eigenvalues[i]
        analytical = pib.analytical_energy(n)
        error = abs(numerical - analytical) / analytical * 100
        print(f"n={n}: E_numerical={numerical:.6f}, E_analytical={analytical:.6f}, error={error:.4f}%")
    
    # Compare wavefunctions
    print("\nWavefunction Overlap with Analytical Solutions:")
    print("-" * 50)
    for i in range(min(3, len(eigenvalues))):
        n = i + 1
        psi_num = pib.get_eigenstate(i)
        psi_ana = pib.analytical_wavefunction(n)
        overlap = abs(np.sum(np.conj(psi_num.psi) * psi_ana.psi) * pib.dx)
        print(f"n={n}: |<ψ_num|ψ_ana>| = {overlap:.6f}")


if __name__ == "__main__":
    main()
