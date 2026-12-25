# Feature resolver version 2

A different feature resolver can be specified with the `resolver` field in
`Cargo.toml`, like this:

```toml
[package]
name = "my-package"
version = "1.0.0"
resolver = "2"
```

See the [resolver versions](../specifying-dependencies/dependency-resolution/resolver-versions.md) section for more detail on specifying resolver
versions.

The version `"2"` resolver avoids unifying features in a few situations where
that unification can be unwanted. The exact situations are described in the
[resolver chapter](../specifying-dependencies/dependency-resolution/features.md#feature-resolver-version-2), but in short, it avoids unifying in these
situations:

* Features enabled on [platform-specific dependencies](../specifying-dependencies/platform-specific-dependencies.md) for [target architectures](../../appendix-glossary/target-and-test-targets.md#target) not
  currently being built are ignored.
* [Build-dependencies](../specifying-dependencies/build-dependencies.md) and proc-macros do not share features with normal
  dependencies.
* [Dev-dependencies](../specifying-dependencies/development-dependencies.md) do not activate features unless building a [Cargo target](../../appendix-glossary/target-and-test-targets.md#target) that
  needs them (like tests or examples).

Avoiding the unification is necessary for some situations. For example, if a
build-dependency enables a `std` feature, and the same dependency is used as a
normal dependency for a `no_std` environment, enabling `std` would break the
build.

However, one drawback is that this can increase build times because the
dependency is built multiple times (each with different features). When using
the version `"2"` resolver, it is recommended to check for dependencies that
are built multiple times to reduce overall build time. If it is not *required*
to build those duplicated packages with separate features, consider adding
features to the `features` list in the [dependency
declaration](dependency-features.md) so that the duplicates end up with the same
features (and thus Cargo will build it only once). You can detect these
duplicate dependencies with the [`cargo tree --duplicates`](../../cargo-commands/manifest-commands/cargo-tree/cargo-tree-description.md)
command. It will show which packages are built multiple times; look for any
entries listed with the same version. See [Inspecting resolved
features](feature-unification.md#inspecting-resolved-features) for more on fetching information on
the resolved features. For build dependencies, this is not necessary if you
are cross-compiling with the `--target` flag because build dependencies are
always built separately from normal dependencies in that scenario.

## Resolver version 2 command-line flags

The `resolver = "2"` setting also changes the behavior of the `--features` and
`--no-default-features` [command-line options](command-line-options-and-combinations.md#command-line-feature-options).

With version `"1"`, you can only enable features for the package in the
current working directory. For example, in a workspace with packages `foo` and
`bar`, and you are in the directory for package `foo`, and ran the command
`cargo build -p bar --features bar-feat`, this would fail because the
`--features` flag only allowed enabling features on `foo`.

With `resolver = "2"`, the features flags allow enabling features for any of
the packages selected on the command-line with `-p` and `--workspace` flags.
For example:

```sh
# This command is allowed with resolver = "2", regardless of which directory
# you are in.
cargo build -p foo -p bar --features foo-feat,bar-feat

# This explicit equivalent works with any resolver version:
cargo build -p foo -p bar --features foo/foo-feat,bar/bar-feat
```

Additionally, with `resolver = "1"`, the `--no-default-features` flag only
disables the default feature for the package in the current directory. With
version "2", it will disable the default features for all workspace members.

Source: [`features`](https://doc.rust-lang.org/1.100.1/cargo/reference/features.html#feature-resolver-version-2).
