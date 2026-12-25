# Stabilized manifest fields and editions

## Edition

Specifying the `edition` in `Cargo.toml` has been stabilized in the 1.31 release.
See [the edition field](../../the-manifest-format/edition-field.md#the-edition-field) for more information
about specifying this field.

## edition 2021

The 2021 edition has been stabilized in the 1.56 release.
See the [`edition` field](../../the-manifest-format/edition-field.md#the-edition-field) for more information on setting the edition.
See [`cargo fix --edition`](../../../cargo-commands/build-commands/cargo-fix/cargo-fix-description.md) and [The Edition Guide](../../../../editions/about-the-edition-guide.md) for more information on migrating existing projects.

## Edition 2024

The 2024 edition has been stabilized in the 1.85 release.
See the [`edition` field](../../the-manifest-format/edition-field.md#the-edition-field) for more information on setting the edition.
See [`cargo fix --edition`](../../../cargo-commands/build-commands/cargo-fix/cargo-fix-description.md) and [The Edition Guide](../../../../editions/about-the-edition-guide.md) for more information on migrating existing projects.

## rust-version

The `rust-version` field in `Cargo.toml` has been stabilized in the 1.56 release.
See the [rust-version field](../../the-manifest-format/rust-version/field-and-its-uses.md#the-rust-version-field) for more
information on using the `rust-version` field and the `--ignore-rust-version` option.

## default-run

The `default-run` feature has been stabilized in the 1.37 release.
See [the `default-run` field](../../the-manifest-format/default-run.md) for more
information about specifying the default target to run.

## rename-dependency

Specifying renamed dependencies in `Cargo.toml` has been stabilized in the 1.31 release.
See [renaming dependencies](../../specifying-dependencies/renaming-dependencies.md)
for more information about renaming dependencies.

## Workspace Inheritance

Workspace Inheritance has been stabilized in the 1.64 release.
See [workspace.package](../../workspaces/workspace-package.md),
[workspace.dependencies](../../workspaces/workspace-dependencies.md),
and [inheriting-a-dependency-from-a-workspace](../../specifying-dependencies/inheriting-from-a-workspace.md)
for more information.

## `[lints]`

[`[lints]`](../../the-manifest-format/lints-section.md#the-lints-section) (enabled via `-Zlints`) has been stabilized in the 1.74 release.

## `[lints.cargo]`

Cargo's linting system and the `[lints.cargo]` table have been stabilized in Rust 1.100.
See the [lints chapter](../../lints/configuring-lints-and-groups.md) and [the lints section](../../the-manifest-format/lints-section.md#the-lints-section)
for information about configuring Cargo lints.

## publish-lockfile

The `publish-lockfile` feature has been removed in the 1.37 release.
The `Cargo.lock` file is always included when a package is published if the
package contains a binary target. `cargo install` requires the `--locked` flag
to use the `Cargo.lock` file.
See [`cargo package`](../../../cargo-commands/publishing-commands/cargo-package/cargo-package-description.md) and
[`cargo install`](../../../cargo-commands/package-commands/cargo-install-description.md) for more information.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#edition).
