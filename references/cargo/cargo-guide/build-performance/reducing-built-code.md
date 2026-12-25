# Reducing built code: unused dependencies and unused features

## Removing unused dependencies

The [`cargo::unused_dependencies`](../../cargo-reference/lints/unused-dependencies.md) will identify most unused dependencies with few false positives.

For everything else, periodically review hidden [`cargo::unused_dependencies`](../../cargo-reference/lints/unused-dependencies.md) results:

```console
$ CARGO_LOG=cargo::diagnostics::rules::unused_dependencies=debug cargo check --workspace --all-targets
```

This will show potential unused dependencies for

- registry and git dependencies
- when your [`package.rust-version`](../../cargo-reference/the-manifest-format/rust-version/field-and-its-uses.md) is too old to use `[lints.cargo]`
- when your dependency *might* be used to constrain a version on a transitive dependency (instead use `[target."cfg(false)".dependencies]`)
- when your dependency *might* be used to activate features on a transitive dependency
- your `[dev-dependencies]` as there is not a way yet to ensure all consumers of these are built

When changing code,
it can be easy to miss that a dependency is no longer used and can be removed.

Trade-offs:

- ✅ Faster full build and link times
- ❌ It takes effort to identify unused dependencies from among the false positives

## Removing unused features from dependencies

Recommendation: Periodically review unused features from dependencies for removal using third-party tools like
[cargo-features-manager](https://crates.io/crates/cargo-features-manager),
[cargo-unused-features](https://crates.io/crates/cargo-unused-features).

When changing code,
it can be easy to miss that a dependency's feature is no longer used and can be removed.
This can reduce the number of transitive dependencies being built or
reduce the amount of code within a crate being built.
When removing features, extra caution is needed because features
may also be used for desired behavior or performance changes
which may not always be obvious from compiling or testing.

Trade-offs:

- ✅ Faster full build and link times
- ❌ May incorrectly flag features as unused

Source: [`build-performance`](https://doc.rust-lang.org/1.100.1/cargo/guide/build-performance.html#reducing-built-code).
