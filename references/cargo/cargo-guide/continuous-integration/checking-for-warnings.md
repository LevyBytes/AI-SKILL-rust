# Checking for warnings in CI with `build.warnings`

Customarily, projects want to be "warnings clean" on official branches while being lax for local development.
[`build.warnings = "deny"`](../../cargo-reference/configuration/compiler-settings/build-warnings.md) can be used to fail a CI job if warnings are present.

An example CI job to check for warnings using GitHub Actions:

```yaml
jobs:
  warnings:
    runs-on: ubuntu-latest
    env:
      CARGO_BUILD_WARNINGS: deny
    steps:
      - uses: actions/checkout@v6
      - run: rustup update stable && rustup default stable
      - run: rustup component add clippy
      - run: cargo clippy --all-targets --all-features --keep-going
```

Considerations:

- CI can fail due to new toolchain versions because there are limited compatibility guarantees around warnings.
  Consider pinning the toolchain version with an automated job that creates a PR to upgrade the toolchain on new releases.
- Balance between exhaustiveness and turnaround time in selecting the combinations of platforms, features, and package/build-target combinations to check
- Some CI systems have direct integration for reporting lints, e.g. using [`clippy-sarif`](https://crates.io/crates/clippy-sarif) with GitHub

Source: [`continuous-integration`](https://doc.rust-lang.org/1.100.1/cargo/guide/continuous-integration.html#checking-for-warnings).
