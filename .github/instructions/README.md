# GitHub Copilot Instructions

This directory contains path-specific instructions for GitHub Copilot to provide better context-aware code suggestions.

## Structure

- **`quantum_core.instructions.md`**: Instructions for the core quantum mechanics engine (state management, operators)
- **`simulations.instructions.md`**: Instructions for quantum system simulations (harmonic oscillator, particle in box, etc.)
- **`visualization.instructions.md`**: Instructions for plotting and visualization code
- **`tests.instructions.md`**: Instructions for writing and maintaining unit tests
- **`utils.instructions.md`**: Instructions for mathematical utility functions

## How It Works

Each `.instructions.md` file contains:
1. YAML frontmatter with `applyTo` pattern to specify which files the instructions apply to
2. Module-specific guidelines, conventions, and best practices

GitHub Copilot automatically uses these instructions when you work on files matching the `applyTo` pattern, providing suggestions that align with your project's architecture and coding standards.

## Project-Wide Instructions

For general project guidelines that apply everywhere, see `.github/copilot-instructions.md`.

## Learn More

- [GitHub Docs: Custom Instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions)
- [Path-Specific Instructions](https://github.blog/changelog/2025-07-23-github-copilot-coding-agent-now-supports-instructions-md-custom-instructions/)
