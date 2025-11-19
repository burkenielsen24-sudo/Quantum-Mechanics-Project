"""
Utility functions for quantum mechanics calculations.
"""
import numpy as np
from typing import Callable, Tuple


def numerical_derivative(f: np.ndarray, dx: float, order: int = 1) -> np.ndarray:
    """
    Compute numerical derivative using finite differences.
    
    Args:
        f: Function values on grid
        dx: Grid spacing
        order: Derivative order (1 or 2)
        
    Returns:
        Numerical derivative
    """
    if order == 1:
        # First derivative using central differences
        df = np.zeros_like(f)
        df[1:-1] = (f[2:] - f[:-2]) / (2 * dx)
        df[0] = (f[1] - f[0]) / dx
        df[-1] = (f[-1] - f[-2]) / dx
        return df
    elif order == 2:
        # Second derivative
        d2f = np.zeros_like(f)
        d2f[1:-1] = (f[2:] - 2*f[1:-1] + f[:-2]) / dx**2
        d2f[0] = (f[1] - 2*f[0] + f[1]) / dx**2
        d2f[-1] = (f[-2] - 2*f[-1] + f[-2]) / dx**2
        return d2f
    else:
        raise ValueError("Only order 1 and 2 derivatives supported")


def gaussian_wavepacket(x: np.ndarray, x0: float, sigma: float, k0: float = 0.0) -> np.ndarray:
    """
    Create Gaussian wave packet.
    
    Args:
        x: Position grid
        x0: Center position
        sigma: Width parameter
        k0: Average momentum
        
    Returns:
        Gaussian wave packet
    """
    return np.exp(-(x - x0)**2 / (2 * sigma**2)) * np.exp(1j * k0 * x)


def normalize_wavefunction(psi: np.ndarray, dx: float) -> np.ndarray:
    """
    Normalize a wave function.
    
    Args:
        psi: Wave function array
        dx: Grid spacing
        
    Returns:
        Normalized wave function
    """
    norm = np.sqrt(np.sum(np.abs(psi)**2) * dx)
    return psi / norm if norm > 0 else psi


def inner_product(psi1: np.ndarray, psi2: np.ndarray, dx: float) -> complex:
    """
    Compute inner product <psi1|psi2>.
    
    Args:
        psi1: First wave function
        psi2: Second wave function
        dx: Grid spacing
        
    Returns:
        Inner product value
    """
    return np.sum(np.conj(psi1) * psi2) * dx


def commutator(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """
    Compute commutator [A, B] = AB - BA.
    
    Args:
        A: First operator
        B: Second operator
        
    Returns:
        Commutator matrix
    """
    return A @ B - B @ A


def uncertainty(psi: np.ndarray, x: np.ndarray, operator: np.ndarray) -> float:
    """
    Calculate uncertainty (standard deviation) of an observable.
    
    Args:
        psi: Wave function
        x: Position grid
        operator: Observable operator
        
    Returns:
        Uncertainty value
    """
    dx = x[1] - x[0]
    
    # <O>
    expectation = np.sum(np.conj(psi) * (operator @ psi)) * dx
    
    # <O²>
    expectation_sq = np.sum(np.conj(psi) * (operator @ (operator @ psi))) * dx
    
    # Δ = √(<O²> - <O>²)
    variance = expectation_sq - expectation**2
    
    return np.sqrt(np.real(variance))


def create_grid(x_min: float, x_max: float, N: int) -> Tuple[np.ndarray, float]:
    """
    Create spatial grid with uniform spacing.
    
    Args:
        x_min: Minimum position
        x_max: Maximum position
        N: Number of points
        
    Returns:
        Tuple of (position array, spacing)
    """
    x = np.linspace(x_min, x_max, N)
    dx = x[1] - x[0]
    return x, dx


def fidelity(psi1: np.ndarray, psi2: np.ndarray, dx: float) -> float:
    """
    Calculate fidelity between two quantum states.
    
    Args:
        psi1: First wave function
        psi2: Second wave function
        dx: Grid spacing
        
    Returns:
        Fidelity value (between 0 and 1)
    """
    overlap = inner_product(psi1, psi2, dx)
    return np.abs(overlap)**2
