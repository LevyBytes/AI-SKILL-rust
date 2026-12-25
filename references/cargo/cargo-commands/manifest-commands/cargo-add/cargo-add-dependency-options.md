# `cargo add`: dependency options `--features`, `--no-default-features`, `--optional`, `--rename`, `--public` and `--dry-run`

**`--dry-run`**

Don’t actually write the manifest

**`--rename` *name***

[Rename](../../../cargo-reference/specifying-dependencies/renaming-dependencies.md) the dependency.

**`--optional`**

Mark the dependency as [optional](../../../cargo-reference/features/optional-dependencies.md).

**`--no-optional`**

Mark the dependency as [required](../../../cargo-reference/features/optional-dependencies.md).

**`--public`**

Mark the dependency as public.

The dependency can be referenced in your library’s public API.

[Unstable (nightly-only)](../../../cargo-reference/unstable-features/dependencies-and-features/public-dependency.md)

**`--no-public`**

Mark the dependency as private.

While you can use the crate in your implementation, it cannot be referenced in your public API.

[Unstable (nightly-only)](../../../cargo-reference/unstable-features/dependencies-and-features/public-dependency.md)

**`--no-default-features`**

Disable the [default features](../../../cargo-reference/features/dependency-features.md).

**`--default-features`**

Re-enable the [default features](../../../cargo-reference/features/dependency-features.md).

**`-F` *features***, **`--features` *features***

Space or comma separated list of [features to
activate](../../../cargo-reference/features/dependency-features.md). When adding multiple
crates, the features for a specific crate may be enabled with
`package-name/feature-name` syntax. This flag may be specified multiple times,
which enables all specified features.

Source: [`cargo-add`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-add.html#dependency-options).
