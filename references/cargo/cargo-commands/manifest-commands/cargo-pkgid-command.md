# `cargo pkgid` command: synopsis, description and examples

## NAME

cargo-pkgid --- Print a fully qualified package specification

## SYNOPSIS

`cargo pkgid` [_options_] [_spec_]

## DESCRIPTION

Given a _spec_ argument, print out the fully qualified package ID specifier
for a package or dependency in the current workspace. This command will
generate an error if _spec_ is ambiguous as to which package it refers to in
the dependency graph. If no _spec_ is given, then the specifier for the local
package is printed.

This command requires that a lockfile is available and dependencies have been
fetched.

A package specifier consists of a name, version, and source URL. You are
allowed to use partial specifiers to succinctly match a specific package as
long as it matches only one package. This specifier is also used by other parts
in Cargo, such as [cargo-metadata(1)](cargo-metadata-command.md) and [JSON messages](../../cargo-reference/external-tools/json-messages-from-a-build.md#json-messages) emitted by Cargo.

The format of a _spec_ can be one of the following:

SPEC Structure             | Example SPEC
---------------------------|--------------
_name_                     | `bitflags`
_name_`@`_version_         | `bitflags@1.0.4`
_url_                      | `https://github.com/rust-lang/cargo`
_url_`#`_version_          | `https://github.com/rust-lang/cargo#0.33.0`
_url_`#`_name_             | `https://github.com/rust-lang/crates.io-index#bitflags`
_url_`#`_name_`@`_version_ | `https://github.com/rust-lang/cargo#crates-io@0.21.0`

The specification grammar can be found in chapter [Package ID Specifications](../../cargo-reference/package-id-specifications.md).

## Package Selection

**`-p` *spec***, **`--package` *spec***

Get the package ID for the given package instead of the current package.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Retrieve package specification for `foo` package:

   ```
   cargo pkgid foo
   ```

2. Retrieve package specification for version 1.0.0 of `foo`:

   ```
   cargo pkgid foo@1.0.0
   ```

3. Retrieve package specification for `foo` from crates.io:

   ```
   cargo pkgid https://github.com/rust-lang/crates.io-index#foo
   ```

4. Retrieve package specification for `foo` from a local package:

   ```
   cargo pkgid file:///path/to/local/package#foo
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-generate-lockfile(1)](cargo-generate-lockfile-command.md), [cargo-metadata(1)](cargo-metadata-command.md),
[Package ID Specifications](../../cargo-reference/package-id-specifications.md), [JSON messages](../../cargo-reference/external-tools/json-messages-from-a-build.md#json-messages)

Source: [`cargo-pkgid`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-pkgid.html).
