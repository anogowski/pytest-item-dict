# Release

Merge tested Conventional Commits into `main`. The release workflow tests the
compatibility matrix, then semantic-release determines whether a release is
needed. If so, it creates a version tag and GitHub release, builds and signs
the distribution, and publishes to TestPyPI and PyPI.

Configure `RELEASE_TOKEN`, the `testpypi` and `pypi` trusted publishers, and
GitHub Pages deployment from GitHub Actions before releasing.
