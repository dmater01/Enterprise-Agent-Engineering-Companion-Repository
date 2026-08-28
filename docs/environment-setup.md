# Environment Setup

## Required

- Linux environment
- CPython 3.11
- Git for source checkout and change inspection

No package installation, network access, credentials, containers, or external services are required.

```bash
python --version
python -m compileall -q examples validators scripts tests
python -m unittest discover -s tests -v
```

Python 3.12 is within the declared compatibility constraint but was not validated by this implementation environment. Public support must not be claimed until its CI job passes in the approved repository.

