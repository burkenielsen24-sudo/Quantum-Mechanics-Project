"""
Unit tests for harmonic oscillator simulation.
"""
import numpy as np
import pytest
from simulations import HarmonicOscillator


def test_harmonic_oscillator_initialization():
    """Test HarmonicOscillator initialization."""
    ho = HarmonicOscillator(omega=1.0, x_min=-5, x_max=5, N=100)
    
    assert ho.omega == 1.0
    assert len(ho.x) == 100
    assert ho.x[0] == pytest.approx(-5.0)
    assert ho.x[-1] == pytest.approx(5.0)


def test_harmonic_potential():
    """Test harmonic potential function."""
    ho = HarmonicOscillator(omega=2.0, N=50)
    x = np.array([0.0, 1.0, 2.0])
    V = ho.potential(x)
    
    # V(x) = 0.5 * m * ω² * x²
    expected = 0.5 * ho.m * ho.omega**2 * x**2
    assert np.allclose(V, expected)


def test_analytical_energy():
    """Test analytical energy eigenvalues."""
    ho = HarmonicOscillator(omega=1.0, hbar=1.0)
    
    # E_n = ℏω(n + 1/2)
    for n in range(5):
        E = ho.analytical_energy(n)
        expected = (n + 0.5)
        assert pytest.approx(E) == expected


def test_numerical_vs_analytical_energies():
    """Compare numerical and analytical energy eigenvalues."""
    ho = HarmonicOscillator(omega=1.0, x_min=-8, x_max=8, N=300)
    eigenvalues, _ = ho.solve(n_states=3)
    
    for n in range(3):
        numerical = eigenvalues[n]
        analytical = ho.analytical_energy(n)
        
        # Should match within 1% for good grid
        relative_error = abs(numerical - analytical) / analytical
        assert relative_error < 0.01


def test_wavefunction_normalization():
    """Test that eigenstates are normalized."""
    ho = HarmonicOscillator(omega=1.0, x_min=-6, x_max=6, N=200)
    ho.solve(n_states=3)
    
    for n in range(3):
        state = ho.get_eigenstate(n)
        norm = np.sum(state.prob_density()) * ho.dx
        assert pytest.approx(norm, abs=1e-6) == 1.0


def test_eigenstate_orthogonality():
    """Test orthogonality of eigenstates."""
    ho = HarmonicOscillator(omega=1.0, x_min=-6, x_max=6, N=200)
    eigenvalues, eigenvectors = ho.solve(n_states=3)
    
    # Eigenvectors from scipy are orthonormal without dx factor
    for i in range(3):
        for j in range(3):
            overlap = np.sum(np.conj(eigenvectors[:, i]) * eigenvectors[:, j])
            if i == j:
                assert pytest.approx(np.abs(overlap), abs=1e-6) == 1.0
            else:
                assert pytest.approx(np.abs(overlap), abs=1e-6) == 0.0
