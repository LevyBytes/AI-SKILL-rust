# Workspaces: the `[workspace]` section with a root package or a virtual manifest

## Workspaces

A *workspace* is a collection of one or more packages, called *workspace
members*, that are managed together.

The key points of workspaces are:

* Common commands can run across all workspace members, like `cargo check --workspace`.
* All packages share a common [`Cargo.lock`](../../cargo-guide/cargo-toml-and-cargo-lock.md) file which resides in the
  *workspace root*.
* All packages share a common [output directory](../build-cache.md), which defaults to a
  directory named `target` in the *workspace root*.
* Sharing package metadata, like with [`workspace.package`](workspace-package.md).
* The [`[patch]`](../specifying-dependencies/overriding-dependencies/patch-section.md#the-patch-section), [`[replace]`](../specifying-dependencies/overriding-dependencies/replace-section.md) and [`[profile.*]`](../profiles/defining-and-changing-profiles.md)
  sections in `Cargo.toml` are only recognized in the *root* manifest, and
  ignored in member crates' manifests.

The root `Cargo.toml` of a workspace supports the following sections:

* [`[workspace]`](#the-workspace-section) --- Defines a workspace.
  * [`resolver`](../specifying-dependencies/dependency-resolution/resolver-versions.md) --- Sets the dependency resolver to use.
  * [`members`](members-exclude-and-default-members.md#the-members-and-exclude-fields) --- Packages to include in the workspace.
  * [`exclude`](members-exclude-and-default-members.md#the-members-and-exclude-fields) --- Packages to exclude from the workspace.
  * [`default-members`](members-exclude-and-default-members.md#the-default-members-field) --- Packages to operate on when a specific package wasn't selected.
  * [`package`](workspace-package.md) --- Keys for inheriting in packages.
  * [`dependencies`](workspace-dependencies.md) --- Keys for inheriting in package dependencies.
  * [`lints`](workspace-lints.md) --- Keys for inheriting in package lints.
  * [`metadata`](workspace-metadata.md) --- Extra settings for external tools.
* [`[patch]`](../specifying-dependencies/overriding-dependencies/patch-section.md#the-patch-section) --- Override dependencies.
* [`[replace]`](../specifying-dependencies/overriding-dependencies/replace-section.md) --- Override dependencies (deprecated).
* [`[profile]`](../profiles/defining-and-changing-profiles.md) --- Compiler settings and optimizations.

## The `[workspace]` section

To create a workspace, you add the `[workspace]` table to a `Cargo.toml`:

```toml
[workspace]
# ...
```

At minimum, a workspace has to have a member, either with a root package or as
a virtual manifest.

### Root package

If the [`[workspace]` section](#the-workspace-section) is added to a
`Cargo.toml` that already defines a `[package]`, the package is
the *root package* of the workspace. The *workspace root* is the directory
where the workspace's `Cargo.toml` is located.

```toml
[workspace]

[package]
name = "hello_world" # the name of the package
version = "0.1.0"    # the current version, obeying semver
```

### Virtual workspace

Alternatively, a `Cargo.toml` file can be created with a `[workspace]` section
but without a [`[package]` section](../the-manifest-format/name-version-and-authors.md). This is called a *virtual
manifest*. This is typically useful when there isn't a "primary" package, or
you want to keep all the packages organized in separate directories.

```toml
# [PROJECT_DIR]/Cargo.toml
[workspace]
members = ["hello_world"]
resolver = "3"
```

```toml
# [PROJECT_DIR]/hello_world/Cargo.toml
[package]
name = "hello_world" # the name of the package
version = "0.1.0"    # the current version, obeying semver
edition = "2024"     # the edition, will have no effect on a resolver used in the workspace
```

By having a workspace without a root package,

- [`resolver`](../specifying-dependencies/dependency-resolution/resolver-versions.md) must be
  set explicitly in virtual workspaces as they have no
  [`package.edition`](../the-manifest-format/edition-field.md#the-edition-field) to infer it from
  [resolver version](../specifying-dependencies/dependency-resolution/resolver-versions.md).
- Commands run in the workspace root will run against all workspace
  members by default, see [`default-members`](members-exclude-and-default-members.md#the-default-members-field).

Source: [`workspaces`](https://doc.rust-lang.org/1.100.1/cargo/reference/workspaces.html).
