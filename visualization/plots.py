"""
Visualization tools for quantum states and simulations.
"""
import numpy as np
import matplotlib.pyplot as plt
from quantum_core import QuantumState
from typing import List, Optional, Tuple


def plot_wavefunction(state: QuantumState, title: str = "Wave Function", 
                      show_real_imag: bool = True, figsize: Tuple[int, int] = (10, 6)):
    """
    Plot wave function components.
    
    Args:
        state: QuantumState to plot
        title: Plot title
        show_real_imag: Whether to show real/imaginary components
        figsize: Figure size tuple
    """
    fig, axes = plt.subplots(2 if show_real_imag else 1, 1, figsize=figsize)
    
    if show_real_imag:
        # Real and imaginary parts
        axes[0].plot(state.x, np.real(state.psi), 'b-', label='Re(ψ)', linewidth=2)
        axes[0].plot(state.x, np.imag(state.psi), 'r--', label='Im(ψ)', linewidth=2)
        axes[0].set_ylabel('ψ(x)', fontsize=12)
        axes[0].set_title(title, fontsize=14)
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)
        
        # Probability density
        axes[1].plot(state.x, state.prob_density(), 'g-', linewidth=2)
        axes[1].fill_between(state.x, state.prob_density(), alpha=0.3, color='g')
        axes[1].set_xlabel('Position x', fontsize=12)
        axes[1].set_ylabel('|ψ(x)|²', fontsize=12)
        axes[1].set_title('Probability Density', fontsize=14)
        axes[1].grid(True, alpha=0.3)
    else:
        # Only probability density
        if isinstance(axes, np.ndarray):
            ax = axes[0]
        else:
            ax = axes
        ax.plot(state.x, state.prob_density(), 'g-', linewidth=2)
        ax.fill_between(state.x, state.prob_density(), alpha=0.3, color='g')
        ax.set_xlabel('Position x', fontsize=12)
        ax.set_ylabel('|ψ(x)|²', fontsize=12)
        ax.set_title(title, fontsize=14)
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig


def plot_energy_levels(eigenvalues: np.ndarray, n_show: int = 5, 
                       figsize: Tuple[int, int] = (8, 6)):
    """
    Plot energy level diagram.
    
    Args:
        eigenvalues: Array of energy eigenvalues
        n_show: Number of levels to show
        figsize: Figure size tuple
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    n_levels = min(n_show, len(eigenvalues))
    
    for i in range(n_levels):
        E = eigenvalues[i]
        ax.hlines(E, 0, 1, colors='b', linewidth=2)
        ax.text(1.1, E, f'n={i}, E={E:.4f}', fontsize=10, va='center')
    
    ax.set_xlim(-0.2, 1.5)
    ax.set_ylabel('Energy', fontsize=12)
    ax.set_title('Energy Level Diagram', fontsize=14)
    ax.set_xticks([])
    ax.grid(True, axis='y', alpha=0.3)
    
    plt.tight_layout()
    return fig


def plot_eigenstates(x: np.ndarray, eigenvectors: np.ndarray, 
                     eigenvalues: np.ndarray, V: np.ndarray,
                     n_states: int = 4, figsize: Tuple[int, int] = (12, 8)):
    """
    Plot multiple eigenstates with energy levels and potential.
    
    Args:
        x: Position grid
        eigenvectors: Matrix of eigenvectors (columns are eigenstates)
        eigenvalues: Array of eigenvalues
        V: Potential energy array
        n_states: Number of states to plot
        figsize: Figure size tuple
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    # Normalize potential for visualization
    V_normalized = V / np.max(np.abs(V)) * np.max(eigenvalues[:n_states]) * 0.8
    ax.plot(x, V_normalized, 'k--', linewidth=2, label='Potential', alpha=0.5)
    
    # Plot each eigenstate shifted by its energy
    colors = plt.cm.viridis(np.linspace(0, 1, n_states))
    
    for i in range(n_states):
        psi = eigenvectors[:, i]
        prob = np.abs(psi)**2
        
        # Scale for visibility
        scale = (eigenvalues[min(i+1, n_states-1)] - eigenvalues[i]) * 0.3 if i < n_states-1 else eigenvalues[i] * 0.1
        prob_scaled = prob / np.max(prob) * scale + eigenvalues[i]
        
        # Energy level line
        ax.hlines(eigenvalues[i], x[0], x[-1], colors='gray', linestyles='--', alpha=0.3)
        
        # Probability density
        ax.plot(x, prob_scaled, color=colors[i], linewidth=2, label=f'n={i}')
        ax.fill_between(x, eigenvalues[i], prob_scaled, alpha=0.2, color=colors[i])
    
    ax.set_xlabel('Position x', fontsize=12)
    ax.set_ylabel('Energy', fontsize=12)
    ax.set_title('Energy Eigenstates', fontsize=14)
    ax.legend(loc='best')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig


def plot_time_evolution(states: List[QuantumState], times: np.ndarray,
                        figsize: Tuple[int, int] = (12, 8)):
    """
    Create animation frames for time evolution.
    
    Args:
        states: List of QuantumState objects at different times
        times: Array of time values
        figsize: Figure size tuple
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    x = states[0].x
    
    for i, (state, t) in enumerate(zip(states, times)):
        ax.clear()
        prob = state.prob_density()
        
        ax.plot(x, prob, 'b-', linewidth=2)
        ax.fill_between(x, prob, alpha=0.3)
        ax.set_xlabel('Position x', fontsize=12)
        ax.set_ylabel('|ψ(x,t)|²', fontsize=12)
        ax.set_title(f'Time Evolution (t = {t:.3f})', fontsize=14)
        ax.set_ylim(0, np.max([s.prob_density().max() for s in states]) * 1.1)
        ax.grid(True, alpha=0.3)
        
        plt.pause(0.1)
    
    return fig


def compare_wavefunctions(states: List[QuantumState], labels: List[str],
                         title: str = "Wavefunction Comparison",
                         figsize: Tuple[int, int] = (10, 6)):
    """
    Compare multiple wavefunctions on the same plot.
    
    Args:
        states: List of QuantumState objects
        labels: Labels for each state
        title: Plot title
        figsize: Figure size tuple
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    colors = plt.cm.tab10(np.linspace(0, 1, len(states)))
    
    for state, label, color in zip(states, labels, colors):
        prob = state.prob_density()
        ax.plot(state.x, prob, linewidth=2, label=label, color=color)
    
    ax.set_xlabel('Position x', fontsize=12)
    ax.set_ylabel('|ψ(x)|²', fontsize=12)
    ax.set_title(title, fontsize=14)
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig
