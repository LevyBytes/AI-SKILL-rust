# Registry sources, local registry sources, directory sources and Git sources

## Registry Sources

A "registry source" is one that works like crates.io itself. It's an index
that conforms to the specification at https://doc.rust-lang.org/cargo/reference/registry-index.html
with a configuration file indicating where to download crates from.

Registry sources can use [either git or sparse HTTP protocol](../../registries/registry-protocols.md):

```toml
# Git protocol
registry = "ssh://git@example.com/path/to/index.git"

# Sparse HTTP protocol
registry = "sparse+https://example.com/path/to/index"

# HTTPS git protocol
registry = "https://example.com/path/to/index"
```

## Local Registry Sources

A "local registry source" is intended to be a subset of another registry
source, but available on the local filesystem (aka vendoring). Local registries
are downloaded ahead of time, typically sync'd with a `Cargo.lock`, and are
made up of a set of `*.crate` files and an index like the normal registry is.

The primary way to manage and create local registry sources is through the
[`cargo-local-registry`](https://crates.io/crates/cargo-local-registry) subcommand,
[available on crates.io](https://crates.io/crates/cargo-local-registry) and can be installed with
`cargo install --locked cargo-local-registry`.

Local registries are contained within one directory and contain a number of
`*.crate` files downloaded from crates.io as well as an `index` directory with
the same format as the crates.io-index project (populated with just entries for
the crates that are present).

## Directory Sources

A "directory source" is similar to a local registry source where it contains a
number of crates available on the local filesystem, suitable for vendoring
dependencies. Directory sources are primarily managed by the `cargo vendor`
subcommand.

Directory sources are distinct from local registries though in that they contain
the unpacked version of `*.crate` files, making it more suitable in some
situations to check everything into source control. A directory source is just a
directory containing a number of other directories which contain the source code
for crates (the unpacked version of `*.crate` files). Currently no restriction
is placed on the name of each directory.

Each crate in a directory source also has an associated metadata file
`.cargo-checksum.json` to protect against accidental modifications.
It is not a security mechanism and does not protect against malicious changes.

## Git sources

Git sources represent repositories used by [git-based dependencies](../git-dependencies.md). They're
used to specify which git-based dependencies should be replaced with alternative sources.

Git sources are *not* related to the [git registries](../../registries/registry-protocols.md),
and can't be used to replace registry sources.

Source: [`source-replacement`](https://doc.rust-lang.org/1.100.1/cargo/reference/source-replacement.html#registry-sources).
