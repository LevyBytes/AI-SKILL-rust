# Verifying latest dependencies in CI

When [specifying dependencies](../../cargo-reference/specifying-dependencies/default-and-caret-version-requirements.md) in
`Cargo.toml`, they generally match a range of versions.
Exhaustively testing all version combination would be unwieldy.
Verifying the latest versions would at least test for users who run [`cargo add`](../../cargo-commands/manifest-commands/cargo-add/cargo-add-description.md) or [`cargo install`](../../cargo-commands/package-commands/cargo-install-description.md).

When testing the latest versions some considerations are:

- Minimizing external factors affecting local development or CI
- Rate of new dependencies being published
- Level of risk a project is willing to accept
- CI costs, including indirect costs like if a CI service has a maximum for
  parallel runners, causing new jobs to be serialized when at the maximum.

Some potential solutions include:

- [Not checking in the `Cargo.lock`](../../faq/cargo-lock-in-version-control.md#why-have-cargolock-in-version-control)
  - Depending on PR velocity, many versions may go untested
  - This comes at the cost of determinism
- Have a CI job verify the latest dependencies but mark it to "continue on failure"
  - Depending on the CI service, failures might not be obvious
  - Depending on PR velocity, may use more resources than necessary
- Have a scheduled CI job to verify latest dependencies
  - A hosted CI service may disable scheduled jobs for repositories that
    haven't been touched in a while, affecting passively maintained packages
  - Depending on the CI service, notifications might not be routed to people
    who can act on the failure
  - If not balanced with dependency publish rate, may not test enough versions
    or may do redundant testing
- Regularly update dependencies through PRs, like with [Dependabot](https://docs.github.com/en/code-security/dependabot/working-with-dependabot) or [RenovateBot](https://renovatebot.com/)
  - Can isolate dependencies to their own PR or roll them up into a single PR
  - Only uses the resources necessary
  - Can configure the frequency to balance CI resources and coverage of dependency versions

An example CI job to verify latest dependencies, using GitHub Actions:

```yaml
jobs:
  latest_deps:
    name: Latest Dependencies
    runs-on: ubuntu-latest
    continue-on-error: true
    env:
      CARGO_RESOLVER_INCOMPATIBLE_RUST_VERSIONS: allow
    steps:
      - uses: actions/checkout@v6
      - run: rustup update stable && rustup default stable
      - run: cargo update --verbose
      - run: cargo build --verbose
      - run: cargo test --verbose
```

Notes:

- [`CARGO_RESOLVER_INCOMPATIBLE_RUST_VERSIONS`](../../cargo-reference/configuration/resolver.md#resolverincompatible-rust-versions) is set to ensure the [resolver](../../cargo-reference/specifying-dependencies/overriding-dependencies/when-to-override.md) doesn't limit selected dependencies because of your project's [Rust version](../../cargo-reference/the-manifest-format/rust-version/field-and-its-uses.md).

For projects with higher risks of per-platform or per-Rust version failures,
more combinations may want to be tested.

Source: [`continuous-integration`](https://doc.rust-lang.org/1.100.1/cargo/guide/continuous-integration.html#verifying-latest-dependencies).
