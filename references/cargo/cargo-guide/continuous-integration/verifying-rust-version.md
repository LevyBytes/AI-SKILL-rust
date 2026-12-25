# Verifying `rust-version` in CI

When publishing packages that specify [`rust-version`](../../cargo-reference/the-manifest-format/rust-version/field-and-its-uses.md#the-rust-version-field),
it is important to verify the correctness of that field.

Some third-party tools that can help with this include:

- [`cargo-msrv`](https://crates.io/crates/cargo-msrv)
- [`cargo-hack`](https://crates.io/crates/cargo-hack)

An example of one way to do this, using GitHub Actions:

```yaml
jobs:
  msrv:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v6
    - uses: taiki-e/install-action@cargo-hack
    - run: cargo hack check --rust-version --workspace --all-targets --ignore-private
```

This tries to balance thoroughness with turnaround time:

- A single platform is used as most projects are platform-agnostic, trusting platform-specific dependencies to verify their behavior.
- `cargo check` is used as most issues contributors will run into are API availability and not behavior.
- Unpublished packages are skipped as this assumes only consumers of the verified project, through a registry, will care about `rust-version`.

Source: [`continuous-integration`](https://doc.rust-lang.org/1.100.1/cargo/guide/continuous-integration.html#verifying-rust-version).
