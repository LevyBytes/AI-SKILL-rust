# Glossary: registry, package registry, index and source

## Registry

A *registry* is a service that contains a collection of downloadable
[*crates*](crate-module-and-artifact.md#crate) that can be installed or used as dependencies for a
[*package*](package-project-workspace-and-member.md#package). The default registry in the Rust ecosystem is
[crates.io](https://crates.io). The registry has an [*index*](#index) which
contains a list of all crates, and tells Cargo how to download the crates that
are needed.

## Package registry

See [*registry*](#registry).

## Index

The *index* is the searchable list of [*crates*](crate-module-and-artifact.md#crate) in a
[*registry*](#registry).

## Source

A *source* is a provider that contains [*crates*](crate-module-and-artifact.md#crate) that may be included
as dependencies for a [*package*](package-project-workspace-and-member.md#package). There are several kinds of
sources:

- **Registry source** --- See [registry](#registry).
- **Local registry source** --- A set of crates stored as compressed files on
  the filesystem. See [Local Registry Sources](../cargo-reference/specifying-dependencies/source-replacement/kinds-of-sources.md#local-registry-sources).
- **Directory source** --- A set of crates stored as uncompressed files on the
  filesystem. See [Directory Sources](../cargo-reference/specifying-dependencies/source-replacement/kinds-of-sources.md#directory-sources).
- **Path source** --- An individual package located on the filesystem (such as a
  [path dependency](../cargo-reference/specifying-dependencies/path-dependencies.md#specifying-path-dependencies)) or a set of multiple packages (such as [path overrides](../cargo-reference/specifying-dependencies/overriding-dependencies/paths-overrides.md)).
- **Git source** --- Packages located in a git repository (such as a [git
  dependency](../cargo-reference/specifying-dependencies/git-dependencies.md) or [git source](../cargo-reference/specifying-dependencies/source-replacement/when-to-replace-a-source.md)).

See [Source Replacement](../cargo-reference/specifying-dependencies/source-replacement/when-to-replace-a-source.md) for more information.

Source: [`glossary`](https://doc.rust-lang.org/1.100.1/cargo/appendix/glossary.html#registry).
