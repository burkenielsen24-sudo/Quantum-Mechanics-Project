"""
Quantum State class for representing and manipulating quantum states.
"""
import numpy as np
from typing import Optional, Tuple


class QuantumState:
    """
    Represents a quantum state with wave function normalization and operations.
    
    Attributes:
        psi (np.ndarray): Complex wave function array
        x (np.ndarray): Position space grid
    """
    
    def __init__(self, psi: np.ndarray, x: np.ndarray, normalize: bool = True):
        """
        Initialize a quantum state.
        
        Args:
            psi: Complex wave function values
            x: Position space coordinates
            normalize: Whether to normalize the wave function
        """
        self.x = x
        self.psi = psi.astype(np.complex128)
        
        if normalize:
            self.normalize()
    
    def normalize(self) -> None:
        """Normalize the wave function."""
        dx = self.x[1] - self.x[0]
        norm = np.sqrt(np.sum(np.abs(self.psi)**2) * dx)
        if norm > 0:
            self.psi /= norm
    
    def prob_density(self) -> np.ndarray:
        """
        Calculate probability density |ψ|².
        
        Returns:
            Probability density array
        """
        return np.abs(self.psi)**2
    
    def expectation_value(self, operator: np.ndarray) -> complex:
        """
        Calculate expectation value <ψ|Ô|ψ>.
        
        Args:
            operator: Operator matrix
            
        Returns:
            Expectation value
        """
        dx = self.x[1] - self.x[0]
        result = np.sum(np.conj(self.psi) * (operator @ self.psi)) * dx
        return result
    
    def apply_operator(self, operator: np.ndarray, normalize: bool = True) -> 'QuantumState':
        """
        Apply an operator to the state.
        
        Args:
            operator: Operator matrix
            normalize: Whether to normalize result
            
        Returns:
            New QuantumState after operator application
        """
        new_psi = operator @ self.psi
        return QuantumState(new_psi, self.x, normalize=normalize)
    
    def __repr__(self) -> str:
        return f"QuantumState(N={len(self.psi)}, x_range=({self.x[0]:.2f}, {self.x[-1]:.2f}))"
