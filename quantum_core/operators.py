"""
Quantum operators and observables.
"""
import numpy as np
import scipy.linalg


def position_operator(x: np.ndarray) -> np.ndarray:
    """
    Create position operator in position basis (diagonal).
    
    Args:
        x: Position space grid
        
    Returns:
        Position operator matrix
    """
    return np.diag(x)


def momentum_operator(x: np.ndarray, hbar: float = 1.0) -> np.ndarray:
    """
    Create momentum operator using finite difference approximation.
    
    Args:
        x: Position space grid
        hbar: Reduced Planck constant
        
    Returns:
        Momentum operator matrix
    """
    N = len(x)
    dx = x[1] - x[0]
    
    # Central difference for momentum
    p = np.zeros((N, N), dtype=np.complex128)
    for i in range(1, N-1):
        p[i, i-1] = -1.0
        p[i, i+1] = 1.0
    
    # Boundary conditions
    p[0, 0] = -1.0
    p[0, 1] = 1.0
    p[-1, -2] = -1.0
    p[-1, -1] = 1.0
    
    return -1j * hbar * p / (2 * dx)


def kinetic_energy_operator(x: np.ndarray, m: float = 1.0, hbar: float = 1.0) -> np.ndarray:
    """
    Create kinetic energy operator T = -ℏ²/(2m) ∇².
    
    Args:
        x: Position space grid
        m: Particle mass
        hbar: Reduced Planck constant
        
    Returns:
        Kinetic energy operator matrix
    """
    N = len(x)
    dx = x[1] - x[0]
    
    # Second derivative using finite differences
    T = np.zeros((N, N))
    for i in range(1, N-1):
        T[i, i-1] = 1.0
        T[i, i] = -2.0
        T[i, i+1] = 1.0
    
    # Boundary conditions
    T[0, 0] = -2.0
    T[0, 1] = 1.0
    T[-1, -2] = 1.0
    T[-1, -1] = -2.0
    
    return -hbar**2 / (2 * m * dx**2) * T


def potential_operator(V: np.ndarray) -> np.ndarray:
    """
    Create potential energy operator (diagonal).
    
    Args:
        V: Potential energy values at each position
        
    Returns:
        Potential operator matrix
    """
    return np.diag(V)


def hamiltonian(x: np.ndarray, V: np.ndarray, m: float = 1.0, hbar: float = 1.0) -> np.ndarray:
    """
    Construct Hamiltonian H = T + V.
    
    Args:
        x: Position space grid
        V: Potential energy values
        m: Particle mass
        hbar: Reduced Planck constant
        
    Returns:
        Hamiltonian operator matrix
    """
    T = kinetic_energy_operator(x, m, hbar)
    V_op = potential_operator(V)
    H = T + V_op
    
    # Ensure Hermiticity
    H = (H + H.conj().T) / 2
    
    return H


def solve_eigenstates(H: np.ndarray, n_states: int = 5) -> tuple:
    """
    Solve for energy eigenstates and eigenvalues.
    
    Args:
        H: Hamiltonian operator
        n_states: Number of lowest energy states to return
        
    Returns:
        Tuple of (eigenvalues, eigenvectors)
    """
    eigenvalues, eigenvectors = scipy.linalg.eigh(H)
    
    # Return only the n_states lowest energy states
    return eigenvalues[:n_states], eigenvectors[:, :n_states]


def is_hermitian(operator: np.ndarray, tol: float = 1e-10) -> bool:
    """
    Check if an operator is Hermitian.
    
    Args:
        operator: Operator matrix
        tol: Tolerance for comparison
        
    Returns:
        True if operator is Hermitian
    """
    return np.allclose(operator, operator.conj().T, atol=tol)
