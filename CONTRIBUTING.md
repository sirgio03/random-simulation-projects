# Contributing to Random Number Generation & Simulation Projects

Thank you for your interest in contributing to this educational project! This document provides guidelines for contributing to the repository.

## How to Contribute

### 1. Fork the Repository
- Click the "Fork" button on the GitHub repository page
- Clone your fork to your local machine:
```bash
git clone https://github.com/yourusername/random-simulation-projects.git
cd random-simulation-projects
```

### 2. Create a Branch
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

### 3. Make Changes
- Follow the coding standards outlined below
- Test your changes thoroughly
- Update documentation if necessary

### 4. Commit Changes
```bash
git add .
git commit -m "Add: Brief description of your changes"
```

### 5. Push and Create Pull Request
```bash
git push origin feature/your-feature-name
```
Then create a pull request on GitHub.

## Coding Standards

### Python Code
- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused on a single task

### Jupyter Notebooks
- Use clear, descriptive cell titles
- Add markdown explanations for complex code
- Keep cells focused on single concepts
- Use consistent formatting

### Documentation
- Update README.md for significant changes
- Add docstrings to new functions
- Update relevant documentation files

## Project Structure

```
se/
├── notebooks/
│   ├── random-generation/     # Random number generation projects
│   └── physics-simulation/   # Physics simulation projects
├── docs/                     # Documentation
├── tests/                    # Test files
└── examples/                 # Example usage
```

## Types of Contributions

### 1. Bug Fixes
- Fix errors in existing code
- Improve error handling
- Correct documentation

### 2. New Features
- Add new random number generation methods
- Implement additional physics simulations
- Create new visualization tools

### 3. Documentation
- Improve existing documentation
- Add tutorials and guides
- Translate documentation to other languages

### 4. Testing
- Add unit tests for new features
- Improve test coverage
- Add integration tests

### 5. Performance
- Optimize existing algorithms
- Improve memory usage
- Enhance visualization performance

## Development Setup

### Prerequisites
- Python 3.7+
- Git
- Jupyter Notebook

### Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/random-simulation-projects.git
cd random-simulation-projects

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install -r requirements.txt[dev]
```

### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Run specific test file
pytest tests/test_random_generator.py
```

## Pull Request Guidelines

### Before Submitting
- [ ] Code follows project style guidelines
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] Commit messages are clear and descriptive

### Pull Request Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Other (please describe)

## Testing
- [ ] Tests pass locally
- [ ] New tests added for new features
- [ ] Documentation updated

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
```

## Code Review Process

### For Contributors
1. Ensure your code is well-documented
2. Add tests for new functionality
3. Update documentation as needed
4. Respond to review feedback promptly

### For Reviewers
1. Check code quality and style
2. Verify tests are adequate
3. Ensure documentation is clear
4. Test functionality manually if needed

## Issue Reporting

### Bug Reports
When reporting bugs, please include:
- Description of the problem
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details (Python version, OS, etc.)

### Feature Requests
When requesting features, please include:
- Description of the feature
- Use case and motivation
- Proposed implementation (if known)
- Examples of similar features

## Community Guidelines

### Be Respectful
- Use welcoming and inclusive language
- Be respectful of differing viewpoints
- Focus on what is best for the community

### Be Constructive
- Provide helpful feedback
- Suggest improvements
- Share knowledge and resources

### Be Patient
- Remember that contributors are volunteers
- Allow time for responses
- Be understanding of different skill levels

## Getting Help

### Documentation
- Check the README.md file
- Review the docs/ directory
- Look at example notebooks

### Community
- Open an issue for questions
- Use GitHub Discussions for general questions
- Check existing issues before creating new ones

## Recognition

Contributors will be recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project documentation

## License

By contributing to this project, you agree that your contributions will be licensed under the same MIT License that covers the project.

## Contact

For questions about contributing, please:
- Open an issue on GitHub
- Contact the maintainers directly
- Use GitHub Discussions for general questions

Thank you for contributing to this educational project!
