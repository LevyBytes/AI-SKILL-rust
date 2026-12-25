# What does "version conflict" mean and how to resolve it?

> failed to select a version for `x` which could resolve this conflict

Have you seen the error message above?

This is one of the most annoying error messages for Cargo users. There are several
situations which may lead to a version conflict. Below we'll walk through possible
causes and provide diagnostic techniques to help you out there:

- The project and its dependencies use [links](../cargo-reference/specifying-dependencies/dependency-resolution/links.md) to repeatedly link the local
  library. Cargo forbids linking two packages with the same native library, so
  even with multiple layers of dependencies it is not allowed. In this case, the
  error message will prompt: `Only one package in the dependency graph may specify the same links value`, you may need to manually check and delete duplicate link
  values. The community also have [conventions in place](../cargo-reference/build-scripts/sys-packages.md) to alleviate this.

- When depending on different crates in the project, if these crates use the same
  dependent library, but the version used is restricted, making it impossible to
  determine the correct version, it will also cause conflicts. The error message
  will prompt: `all possible versions conflict with previously selected packages`.
  You may need to modify the version requirements to make them consistent.

- If there are multiple versions of dependencies in the project, when using
  [`direct-minimal-versions`](../cargo-reference/unstable-features/dependencies-and-features/minimal-versions-and-direct-minimal-versions.md#direct-minimal-versions), the minimum version requirements cannot be met,
  which will cause conflicts. You may need to modify version requirements of your
  direct dependencies to meet the minimum SemVer version accordingly.

- If the dependent crate does not have the features you choose, it will also
  cause conflicts. At this time, you need to check the dependent version and its
  features.

- Conflicts may occur when merging branches or PRs, if there are non-trivial
  conflicts, you can reset all "yours" changes, fix all other conflicts in the
  branch, and then run some cargo command (like `cargo tree` or `cargo check`),
  which should re-update the lockfile with your own local changes. If you previously
  ran some `cargo update` commands in your branch, you can re-run them that this
  time. The community has been looking to resolve merge conflicts with `Cargo.lock`
  and `Cargo.toml` using a [custom merge tool](https://github.com/rust-lang/cargo/issues/1818).

Source: [`faq`](https://doc.rust-lang.org/1.100.1/cargo/faq.html#what-does-version-conflict-mean-and-how-to-resolve-it).
