# Support Policy

Support is best effort, with no service-level agreement, guaranteed response time, or guaranteed fix schedule. The primary maintainer triages work as time permits.

## Channels

- Reproducible bugs: GitHub Issues
- Bounded feature proposals and usage discussion: GitHub Discussions
- Vulnerabilities: the private process in [SECURITY.md](SECURITY.md), never public issues

## Supported scope

CPython 3.11 on Linux is supported with no third-party runtime dependencies. CPython 3.12 becomes supported when its approved GitHub Actions job passes for the release candidate. Cloud services, model providers, production data stores, Windows, macOS, containers, Kubernetes, and instructor solutions are unsupported unless a later release explicitly validates them.

Bug fixes preserve canonical meaning and normally enter patch releases. Backward-compatible companion features may enter minor releases. Breaking behavior requires a major repository release, migration notes, and repository-owner approval. Security or legal issues may require immediate withdrawal.

Only the current repository release is maintained. This policy should be revisited when a backup maintainer or a new book edition is introduced.

See [Runtime Support](docs/runtime-support.md), [VERSIONING.md](VERSIONING.md), [RELEASE.md](RELEASE.md), and [GOVERNANCE.md](GOVERNANCE.md).

