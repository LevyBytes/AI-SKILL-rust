# Continuous integration for Cargo packages

- Open when writing `.github/workflows/ci.yml` that builds and tests on the stable, beta and nightly toolchains. [GitHub Actions workflow for a Cargo package](github-actions.md).
- Open when writing `.gitlab-ci.yml` with a stable job and a nightly job that may fail. [GitLab CI pipeline for a Cargo package](gitlab-ci.md).
- Open when a project hosted on SourceHut needs a `.build.yml` that tests several toolchains. [builds.sr.ht manifest for a Cargo package](builds-sr-ht.md).
- Open when writing `.circleci/config.yml` for a Rust project. [CircleCI configuration for a Cargo package](circleci.md).
- Open when a job should run `cargo update` and test against the newest matching versions, on a schedule or without blocking merges. [Verifying latest dependencies in CI](verifying-latest-dependencies.md).
- Open when a job must prove that a package still compiles on its minimum supported toolchain, for example with `cargo-hack`. [Verifying `rust-version` in CI](verifying-rust-version.md).
- Open when a job should fail on compiler or lint warnings without making local development strict. [Checking for warnings in CI with `build.warnings`](checking-for-warnings.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
