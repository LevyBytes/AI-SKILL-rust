# Why have `Cargo.lock` in version control?

While [`cargo new`](../cargo-commands/package-commands/cargo-new-command.md) defaults to tracking `Cargo.lock` in version control,
whether you do is dependent on the needs of your package.

The purpose of a `Cargo.lock` lockfile is to describe the state of the world at
the time of a successful build.
Cargo uses the lockfile to provide deterministic builds at different times and
on different systems,
by ensuring that the exact same dependencies and versions are used as when the
`Cargo.lock` file was originally generated.

Deterministic builds help with

- Running `git bisect` to find the root cause of a bug
- Ensuring CI only fails due to new commits and not external factors
- Reducing confusion when contributors see different behavior as compared to
  other contributors or CI

Having this snapshot of dependencies can also help when projects need to be
verified against consistent versions of dependencies, like when

- Verifying a minimum-supported Rust version (MSRV) that is less than the latest
  version of a dependency supports
- Verifying human readable output which won't have compatibility guarantees
  (e.g. snapshot testing error messages to ensure they are "understandable", a
  metric too fuzzy to automate)

However, this determinism can give a false sense of security because
`Cargo.lock` does not affect the consumers of your package, only `Cargo.toml` does that.
For example:

- [`cargo install`](../cargo-commands/package-commands/cargo-install-description.md) will select the latest dependencies unless
[`--locked`](../cargo-commands/shared-options/lockfile-network-and-manifest-options.md) is passed in.
- New dependencies, like those added with [`cargo add`](../cargo-commands/manifest-commands/cargo-add/cargo-add-description.md), will be locked to the latest version

The lockfile can also be a source of merge conflicts.

For strategies to verify newer versions of dependencies via CI,
see [Verifying Latest Dependencies](../cargo-guide/continuous-integration/verifying-latest-dependencies.md).

Source: [`faq`](https://doc.rust-lang.org/1.100.1/cargo/faq.html#why-have-cargolock-in-version-control).
