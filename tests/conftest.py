"""
Test configuration and fixtures.
"""
import pytest
import numpy as np


@pytest.fixture
def simple_grid():
    """Create a simple spatial grid for testing."""
    return np.linspace(-5, 5, 100)


@pytest.fixture
def gaussian_wavefunction(simple_grid):
    """Create a normalized Gaussian wave function."""
    x = simple_grid
    psi = np.exp(-x**2 / 2)
    dx = x[1] - x[0]
    norm = np.sqrt(np.sum(np.abs(psi)**2) * dx)
    return psi / norm
