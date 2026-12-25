# The `[package]` section: `name`, `version` and the deprecated `authors`

The first section in a `Cargo.toml` is `[package]`.

```toml
[package]
name = "hello_world" # the name of the package
version = "0.1.0"    # the current version, obeying semver
```

The only field required by Cargo is [`name`](#the-name-field). If publishing to
a registry, the registry may require additional fields. See the notes below and
[the publishing chapter](../../cargo-guide/publishing-on-crates-io/account-and-api-token.md) for requirements for publishing to
[crates.io](https://crates.io/).

## The `name` field

The package name is an identifier used to refer to the package. It is used
when listed as a dependency in another package, and as the default name of
inferred lib and bin targets.

The name must use only [alphanumeric](../../../core/primitive-types/char-type/unicode-properties/is-alphabetic-is-numeric-and-is-alphanumeric.md#is_alphanumeric) characters or `-` or `_`, and cannot be empty.

Note that [`cargo new`](../../cargo-commands/package-commands/cargo-new-command.md) and [`cargo init`](../../cargo-commands/package-commands/cargo-init-command.md) impose some additional restrictions on
the package name, such as enforcing that it is a valid Rust identifier and not
a keyword. [crates.io](https://crates.io/) imposes even more restrictions, such as:

- Only ASCII characters are allowed.
- Do not use reserved names.
- Do not use special Windows names such as "nul".
- Use a maximum of 64 characters of length.

## The `version` field

The `version` field is formatted according to the [SemVer](https://semver.org) specification:

Versions must have three numeric parts,
the major version, the minor version, and the patch version.

A pre-release part can be added after a dash such as `1.0.0-alpha`.
The pre-release part may be separated with periods to distinguish separate
components. Numeric components will use numeric comparison while
everything else will be compared lexicographically.
For example, `1.0.0-alpha.11` is higher than `1.0.0-alpha.4`.

A metadata part can be added after a plus, such as `1.0.0+21AF26D3`.
This is for informational purposes only and is generally ignored by Cargo.

Cargo bakes in the concept of [Semantic Versioning](https://semver.org/),
so versions are considered [compatible](../sem-ver-compatibility/how-to-read-this-guide.md) if their left-most non-zero major/minor/patch component is the same.
See the [Resolver](../specifying-dependencies/overriding-dependencies/when-to-override.md) chapter for more information on how Cargo uses versions to
resolve dependencies.

This field is optional and defaults to `0.0.0`.  The field is required for publishing packages.

> **MSRV:** Before 1.75, this field was required

## The `authors` field

> [!IMPORTANT]
> This field is deprecated.

The optional `authors` field lists in an array the people or organizations that are considered
the "authors" of the package. An optional email address may be included within angled brackets at
the end of each author entry.

```toml
[package]
# ...
authors = ["Graydon Hoare", "Fnu Lnu <no-reply@rust-lang.org>"]
```

This field is surfaced in package metadata and in the `CARGO_PKG_AUTHORS`
environment variable within `build.rs` for backwards compatibility.

Source: [`manifest`](https://doc.rust-lang.org/1.100.1/cargo/reference/manifest.html#the-package-section).
