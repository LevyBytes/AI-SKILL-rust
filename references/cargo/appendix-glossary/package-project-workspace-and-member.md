# Glossary: package, project, spec, workspace and member

## Package

A *package* is a collection of source files and a `Cargo.toml`
[*manifest*](manifest-and-lock-file.md#manifest) file which describes the package. A package has a name
and version which is used for specifying dependencies between packages.

A package contains multiple [*targets*](target-and-test-targets.md#target), each of which is a
[*crate*](crate-module-and-artifact.md#crate). The `Cargo.toml` file describes the type of the crates
(binary or library) within the package, along with some metadata about each
one --- how each is to be built, what their direct dependencies are, etc., as
described throughout this book.

The *package root* is the directory where the package's `Cargo.toml` manifest
is located. (Compare with [*workspace root*](#workspace).)

The [*package ID specification*](../cargo-reference/package-id-specifications.md), or *SPEC*, is a string used to
uniquely reference a specific version of a package from a specific source.

Small to medium sized Rust projects will only need a single package, though it
is common for them to have multiple crates.

Larger projects may involve multiple packages, in which case Cargo
[*workspaces*](#workspace) can be used to manage common dependencies and other
related metadata between the packages.

## Project

Another name for a [package](#package).

## Spec

See [package ID specification](#package).

## Workspace

A [*workspace*](../cargo-reference/workspaces/root-package-and-virtual-manifest.md) is a collection of one or more
[*packages*](#package) that share common dependency resolution (with a shared
`Cargo.lock` [*lock file*](manifest-and-lock-file.md#lock-file)), output directory, and various
settings such as profiles.

A [*virtual workspace*](../cargo-reference/workspaces/root-package-and-virtual-manifest.md) is a workspace where the root `Cargo.toml`
[*manifest*](manifest-and-lock-file.md#manifest) does not define a package, and only lists the
workspace [*members*](#member).

The *workspace root* is the directory where the workspace's `Cargo.toml`
manifest is located. (Compare with [*package root*](#package).)

## Member

A *member* is a [*package*](#package) that belongs to a
[*workspace*](#workspace).

Source: [`glossary`](https://doc.rust-lang.org/1.100.1/cargo/appendix/glossary.html#package).
