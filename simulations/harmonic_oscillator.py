"""
Quantum harmonic oscillator simulation.
"""
import numpy as np
import math
from simulations.base import QuantumSimulation
from quantum_core import QuantumState


class HarmonicOscillator(QuantumSimulation):
    """
    1D Quantum Harmonic Oscillator: V(x) = (1/2) m ω² x²
    """
    
    def __init__(self, omega: float = 1.0, x_min: float = -5.0, x_max: float = 5.0, 
                 N: int = 200, m: float = 1.0, hbar: float = 1.0):
        """
        Initialize harmonic oscillator.
        
        Args:
            omega: Angular frequency
            x_min: Minimum position
            x_max: Maximum position
            N: Number of grid points
            m: Particle mass
            hbar: Reduced Planck constant
        """
        super().__init__(x_min, x_max, N, m, hbar)
        self.omega = omega
    
    def potential(self, x: np.ndarray) -> np.ndarray:
        """
        Harmonic potential V(x) = (1/2) m ω² x².
        
        Args:
            x: Position array
            
        Returns:
            Potential energy values
        """
        return 0.5 * self.m * self.omega**2 * x**2
    
    def analytical_energy(self, n: int) -> float:
        """
        Analytical energy eigenvalue: E_n = ℏω(n + 1/2).
        
        Args:
            n: Quantum number (0-based)
            
        Returns:
            Energy eigenvalue
        """
        return self.hbar * self.omega * (n + 0.5)
    
    def analytical_wavefunction(self, n: int) -> QuantumState:
        """
        Analytical wavefunction using Hermite polynomials.
        
        Args:
            n: Quantum number (0-based)
            
        Returns:
            Analytical quantum state
        """
        # Natural length scale
        alpha = np.sqrt(self.m * self.omega / self.hbar)
        
        # Hermite polynomial coefficients
        y = alpha * self.x
        
        if n == 0:
            H_n = np.ones_like(y)
        elif n == 1:
            H_n = 2 * y
        elif n == 2:
            H_n = 4 * y**2 - 2
        elif n == 3:
            H_n = 8 * y**3 - 12 * y
        elif n == 4:
            H_n = 16 * y**4 - 48 * y**2 + 12
        else:
            # Use recursion for higher n
            H_nm2 = np.ones_like(y)
            H_nm1 = 2 * y
            for i in range(2, n + 1):
                H_n = 2 * y * H_nm1 - 2 * (i - 1) * H_nm2
                H_nm2 = H_nm1
                H_nm1 = H_n
        
        # Normalization constant
        norm = (alpha / np.sqrt(np.pi * 2**n * math.factorial(n)))**0.5
        
        # Wave function
        psi = norm * np.exp(-y**2 / 2) * H_n
        
        return QuantumState(psi, self.x, normalize=True)


def main():
    """Run harmonic oscillator simulation example."""
    # Create harmonic oscillator
    ho = HarmonicOscillator(omega=1.0, x_min=-6, x_max=6, N=300)
    
    # Solve for energy eigenstates
    eigenvalues, _ = ho.solve(n_states=5)
    
    print("Quantum Harmonic Oscillator Simulation")
    print("=" * 50)
    print(f"Grid: {ho.N} points from {ho.x[0]:.2f} to {ho.x[-1]:.2f}")
    print(f"Parameters: m={ho.m}, ω={ho.omega}, ℏ={ho.hbar}")
    print("\nEnergy Eigenvalues:")
    print("-" * 50)
    
    for n in range(len(eigenvalues)):
        numerical = eigenvalues[n]
        analytical = ho.analytical_energy(n)
        error = abs(numerical - analytical) / analytical * 100
        print(f"n={n}: E_numerical={numerical:.6f}, E_analytical={analytical:.6f}, error={error:.4f}%")
    
    # Compare wavefunctions
    print("\nWavefunction Overlap with Analytical Solutions:")
    print("-" * 50)
    for n in range(min(3, len(eigenvalues))):
        psi_num = ho.get_eigenstate(n)
        psi_ana = ho.analytical_wavefunction(n)
        overlap = abs(np.sum(np.conj(psi_num.psi) * psi_ana.psi) * ho.dx)
        print(f"n={n}: |<ψ_num|ψ_ana>| = {overlap:.6f}")


if __name__ == "__main__":
    main()
