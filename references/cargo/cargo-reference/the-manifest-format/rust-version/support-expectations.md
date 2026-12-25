# Support expectations behind a declared Rust version

These are general expectations; some packages may document when they do not follow these.

**Complete:**

All functionality, including binaries and API, are available on the supported Rust versions under every [feature](../../features/defining-features.md).

**Verified:**

A package's functionality is verified on its supported Rust versions, including automated testing.
See also our
[Rust version CI guide](../../../cargo-guide/continuous-integration/verifying-rust-version.md).

**Patchable:**

When licenses allow it,
users can [override their local dependency](../../specifying-dependencies/overriding-dependencies/when-to-override.md) with a fork of your package.
In this situation, Cargo may load the entire workspace for the patched dependency which should work on the supported Rust versions, even if other packages in the workspace have different supported Rust versions.

**Dependency Support:**

In support of the above,
it is expected that each dependency's version-requirement supports at least one version compatible with your `rust-version`.
However,
it is **not** expected that the dependency specification excludes versions incompatible with your `rust-version`.
In fact, supporting both allows you to balance the needs of users that support older Rust versions with those that don't.

Source: [`rust-version`](https://doc.rust-lang.org/1.100.1/cargo/reference/rust-version.html#support-expectations).
