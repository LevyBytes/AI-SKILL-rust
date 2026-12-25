# Resolve features for the whole workspace with `resolver.feature-unification`

Consider: adding to your project's `.cargo/config.toml`

```toml
[resolver]
feature-unification = "workspace"
```

When invoking `cargo`,
[features get activated](../../cargo-reference/specifying-dependencies/dependency-resolution/features.md) based on which workspace members you have selected.
However, when contributing to an application,
you may need to build and test various packages within the application,
which can cause extraneous rebuilds because different sets of features may be activated for common dependencies.
With [`feature-unification`](../../cargo-reference/unstable-features/dependencies-and-features/feature-unification.md),
you can reuse more dependency builds by ensuring the same set of dependency features are activated,
independent of which package you are currently building and testing.

Trade-offs:

- ✅ Fewer rebuilds when building different packages in a workspace
- ❌ **Requires using nightly Rust and an [unstable Cargo feature](../../cargo-reference/unstable-features/dependencies-and-features/feature-unification.md)**
- ❌ A package activating a feature can mask bugs in other packages that should activate it but don't
- ❌ If the feature unification from `--workspace` doesn't work for you, then this won't either

Source: [`build-performance`](https://doc.rust-lang.org/1.100.1/cargo/guide/build-performance.html#resolve-features-for-the-whole-workspace).
