"""
Unit tests for quantum operators.
"""
import numpy as np
import pytest
from quantum_core import operators


def test_position_operator():
    """Test position operator creation."""
    x = np.linspace(-5, 5, 50)
    x_op = operators.position_operator(x)
    
    # Should be diagonal
    assert np.allclose(x_op, np.diag(np.diag(x_op)))
    
    # Diagonal should be x values
    assert np.allclose(np.diag(x_op), x)


def test_kinetic_energy_operator_hermiticity():
    """Test that kinetic energy operator is Hermitian."""
    x = np.linspace(-5, 5, 50)
    T = operators.kinetic_energy_operator(x)
    
    # Should be Hermitian
    assert operators.is_hermitian(T, tol=1e-8)


def test_hamiltonian_hermiticity():
    """Test that Hamiltonian is Hermitian."""
    x = np.linspace(-5, 5, 50)
    V = 0.5 * x**2  # Harmonic potential
    
    H = operators.hamiltonian(x, V)
    
    # Should be Hermitian
    assert operators.is_hermitian(H, tol=1e-8)


def test_solve_eigenstates():
    """Test eigenstate solving."""
    x = np.linspace(-5, 5, 50)
    V = 0.5 * x**2
    
    H = operators.hamiltonian(x, V)
    eigenvalues, eigenvectors = operators.solve_eigenstates(H, n_states=3)
    
    # Should have correct number of states
    assert len(eigenvalues) == 3
    assert eigenvectors.shape[1] == 3
    
    # Eigenvalues should be in ascending order
    assert np.all(eigenvalues[:-1] <= eigenvalues[1:])
    
    # Eigenvectors from scipy are orthonormal but not normalized with dx
    # They satisfy <ψ_i|ψ_j> = δ_ij without the dx factor
    for i in range(3):
        for j in range(3):
            overlap = np.sum(np.conj(eigenvectors[:, i]) * eigenvectors[:, j])
            if i == j:
                assert pytest.approx(np.abs(overlap), abs=1e-6) == 1.0
            else:
                assert pytest.approx(np.abs(overlap), abs=1e-6) == 0.0


def test_is_hermitian():
    """Test Hermitian check function."""
    # Hermitian matrix
    H = np.array([[1, 1j], [-1j, 2]], dtype=np.complex128)
    assert operators.is_hermitian(H)
    
    # Non-Hermitian matrix
    A = np.array([[1, 2], [3, 4]], dtype=np.complex128)
    assert not operators.is_hermitian(A)
