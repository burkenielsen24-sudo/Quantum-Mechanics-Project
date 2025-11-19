"""
Unit tests for QuantumState class.
"""
import numpy as np
import pytest
from quantum_core import QuantumState


def test_quantum_state_initialization():
    """Test QuantumState initialization and normalization."""
    x = np.linspace(-5, 5, 100)
    psi = np.exp(-x**2)
    
    state = QuantumState(psi, x)
    
    # Check normalization
    dx = x[1] - x[0]
    norm = np.sum(state.prob_density()) * dx
    assert pytest.approx(norm, abs=1e-6) == 1.0


def test_probability_density():
    """Test probability density calculation."""
    x = np.linspace(-5, 5, 100)
    psi = np.ones(len(x), dtype=np.complex128)
    
    state = QuantumState(psi, x, normalize=True)
    prob = state.prob_density()
    
    # Should be real and positive
    assert np.all(prob >= 0)
    assert np.all(np.imag(prob) == 0)


def test_expectation_value():
    """Test expectation value calculation."""
    x = np.linspace(-5, 5, 100)
    psi = np.exp(-x**2)
    
    state = QuantumState(psi, x, normalize=True)
    
    # Position operator (diagonal)
    x_op = np.diag(x)
    
    # Expectation value should be near 0 for symmetric state
    expectation = state.expectation_value(x_op)
    assert pytest.approx(np.real(expectation), abs=1e-6) == 0.0


def test_apply_operator():
    """Test operator application."""
    x = np.linspace(-5, 5, 100)
    psi = np.ones(len(x), dtype=np.complex128)
    
    state = QuantumState(psi, x, normalize=True)
    
    # Identity operator
    I = np.eye(len(x))
    new_state = state.apply_operator(I)
    
    # Should be essentially unchanged
    assert np.allclose(new_state.psi, state.psi)


def test_normalization_preservation():
    """Test that normalization is preserved."""
    x = np.linspace(-5, 5, 100)
    psi = np.exp(-x**2 / 2) * np.exp(1j * x)
    
    state = QuantumState(psi, x, normalize=True)
    
    dx = x[1] - x[0]
    norm = np.sum(state.prob_density()) * dx
    
    assert pytest.approx(norm, abs=1e-6) == 1.0
