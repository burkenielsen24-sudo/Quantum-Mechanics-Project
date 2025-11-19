"""
Base simulation framework for quantum systems.
"""
import numpy as np
from abc import ABC, abstractmethod
from quantum_core import QuantumState, hamiltonian, solve_eigenstates
from typing import Tuple, Optional


class QuantumSimulation(ABC):
    """
    Abstract base class for quantum system simulations.
    """
    
    def __init__(self, x_min: float, x_max: float, N: int, m: float = 1.0, hbar: float = 1.0):
        """
        Initialize simulation parameters.
        
        Args:
            x_min: Minimum position
            x_max: Maximum position
            N: Number of grid points
            m: Particle mass
            hbar: Reduced Planck constant
        """
        self.x = np.linspace(x_min, x_max, N)
        self.N = N
        self.m = m
        self.hbar = hbar
        self.dx = self.x[1] - self.x[0]
        
        self._H = None
        self._eigenvalues = None
        self._eigenvectors = None
    
    @abstractmethod
    def potential(self, x: np.ndarray) -> np.ndarray:
        """
        Define the potential energy function.
        
        Args:
            x: Position array
            
        Returns:
            Potential energy values
        """
        pass
    
    def build_hamiltonian(self) -> np.ndarray:
        """
        Build the Hamiltonian for this system.
        
        Returns:
            Hamiltonian matrix
        """
        V = self.potential(self.x)
        self._H = hamiltonian(self.x, V, self.m, self.hbar)
        return self._H
    
    def solve(self, n_states: int = 5) -> Tuple[np.ndarray, np.ndarray]:
        """
        Solve for energy eigenstates.
        
        Args:
            n_states: Number of states to compute
            
        Returns:
            Tuple of (eigenvalues, eigenvectors)
        """
        if self._H is None:
            self.build_hamiltonian()
        
        self._eigenvalues, self._eigenvectors = solve_eigenstates(self._H, n_states)
        return self._eigenvalues, self._eigenvectors
    
    def get_eigenstate(self, n: int) -> QuantumState:
        """
        Get the nth energy eigenstate.
        
        Args:
            n: State index (0-based)
            
        Returns:
            QuantumState object
        """
        if self._eigenvectors is None:
            self.solve()
        
        psi = self._eigenvectors[:, n]
        return QuantumState(psi, self.x, normalize=True)
    
    def time_evolution(self, initial_state: QuantumState, t: float) -> QuantumState:
        """
        Evolve a state in time using energy eigenbasis.
        
        Args:
            initial_state: Initial quantum state
            t: Time
            
        Returns:
            Evolved quantum state
        """
        if self._eigenvalues is None or self._eigenvectors is None:
            self.solve(n_states=self.N)
        
        # Decompose initial state in energy eigenbasis
        coeffs = np.zeros(len(self._eigenvalues), dtype=np.complex128)
        for i in range(len(self._eigenvalues)):
            psi_n = self._eigenvectors[:, i]
            coeffs[i] = np.sum(np.conj(psi_n) * initial_state.psi) * self.dx
        
        # Time evolution: c_n(t) = c_n(0) * exp(-i E_n t / ℏ)
        psi_t = np.zeros(self.N, dtype=np.complex128)
        for i in range(len(self._eigenvalues)):
            phase = np.exp(-1j * self._eigenvalues[i] * t / self.hbar)
            psi_t += coeffs[i] * phase * self._eigenvectors[:, i]
        
        return QuantumState(psi_t, self.x, normalize=True)
