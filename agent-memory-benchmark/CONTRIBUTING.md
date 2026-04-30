# Contribution Guidelines

Thank you for your interest in contributing to the Agent Memory Benchmark project!

## How to Contribute

### Reporting Bugs

Before creating bug reports, please check the existing issues as you might find that the same problem has already been reported.

When creating a bug report, please include:
- A clear and descriptive title
- Steps to reproduce the issue
- Expected behavior
- Actual behavior
- Screenshots or logs if applicable
- Your environment (OS, Python version, etc.)

### Suggesting Enhancements

Enhancement suggestions are welcome! Please:
- Use a clear and descriptive title
- Provide a detailed description of the suggested enhancement
- Explain why this enhancement would be useful
- Provide examples of how the enhancement would work

### Adding New Frameworks

To add a new memory framework to the benchmark:

1. Create a new directory in `implementations/your-framework/`
2. Implement the benchmark following the pattern of existing frameworks
3. Add a README.md explaining the framework
4. Update the main README.md with the new framework
5. Test thoroughly before submitting a PR

### Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and small
- Add comments for complex logic

### Testing

- Ensure all tests pass before submitting
- Add tests for new features
- Test on multiple Python versions if possible

## Development Setup

```bash
# Clone the repository
git clone https://github.com/votre-username/agent-memory-benchmark.git
cd agent-memory-benchmark

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/
```

## Pull Request Process

1. Fork the repository
2. Create a new branch for your feature (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### PR Guidelines

- Keep PRs focused and small
- Write clear commit messages
- Update documentation as needed
- Respond to review comments promptly

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

Feel free to open an issue for any questions about contributing!
