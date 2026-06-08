# Contributing Guide

Thank you for contributing to this project.

## Branch Strategy

- `main`: stable branch
- `dev`: active development branch
- Feature branches: `feature/<short-description>`
- Fix branches: `fix/<short-description>`

## Development Setup

1. Fork or clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirement.txt
```

## Pull Request Process

1. Create a branch from `dev`.
2. Keep commits small and meaningful.
3. Ensure code/notebook changes are reproducible.
4. Update `README.md` if behavior changes.
5. Open a PR with clear context and test notes.

## Commit Message Style

Use conventional style where possible:

- `feat:`
- `fix:`
- `chore:`
- `docs:`
- `refactor:`
- `test:`

Example:

```text
feat: add risk-segment export for HR reporting
```

## Security and Secrets

- Never commit `.env` or credentials.
- Use `.env.example` for placeholder keys.

## Reporting Issues

Use the GitHub issue templates and include:

- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details
