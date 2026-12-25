# Migrating multiple configurations and a large project or workspace

`cargo fix` can only work with a single configuration at a time.
If you use [Cargo features](../../cargo/cargo-reference/features/defining-features.md) or [conditional compilation](../../language/conditional-compilation/configuration-predicates.md), then you may need to run `cargo fix` multiple times with different flags.

For example, if you have code that uses `#[cfg]` attributes to include different code for different platforms, you may need to run `cargo fix` with the `--target` option to fix for different targets.
This may require moving your code between machines if you don't have cross-compiling available.

Similarly, if you have conditions on Cargo features, like `#[cfg(feature = "my-optional-thing")]`, it is recommended to use the `--all-features` flag to allow `cargo fix` to migrate all the code behind those feature gates.
If you want to migrate feature code individually, you can use the `--features` flag to migrate one at a time.

## Migrating a large project or workspace

You can migrate a large project incrementally to make the process easier if you run into problems.

In a [Cargo workspace](../../cargo/cargo-reference/workspaces/root-package-and-virtual-manifest.md), each package defines its own edition, so the process naturally involves migrating one package at a time.

Within a [Cargo package](../../cargo/cargo-reference/the-manifest-format/name-version-and-authors.md), you can either migrate the entire package at once, or migrate individual [Cargo targets](../../cargo/cargo-reference/the-manifest-format/cargo-targets/library-and-binaries.md) one at a time.
For example, if you have multiple binaries, tests, and examples, you can use specific target selection flags with `cargo fix --edition` to migrate just that one target.
By default, `cargo fix` uses `--all-targets`.

For even more advanced cases, you can specify the edition for each individual target in `Cargo.toml` like this:

```toml
[[bin]]
name = "my-binary"
edition = "2018"
```

This usually should not be required, but is an option if you have a lot of targets and are having difficulty migrating them all together.

Source: [`advanced-migrations`](https://doc.rust-lang.org/1.100.1/edition-guide/editions/advanced-migrations.html#migrating-multiple-configurations).
