# `cargo metadata` command with `--no-deps`, `--format-version` and `--filter-platform`

## NAME

cargo-metadata --- Machine-readable metadata about the current package

## SYNOPSIS

`cargo metadata` [_options_]

## DESCRIPTION

Output JSON to stdout containing information about the workspace members and
resolved dependencies of the current package.

The output format is subject to change in future versions of Cargo. It
is recommended to include the `--format-version` flag to future-proof your code
and ensure the output is in the format you are expecting. For more on the
expectations, see ["Compatibility"](#compatibility).

See the [cargo_metadata crate](https://crates.io/crates/cargo_metadata)
for a Rust API for reading the metadata.

## OUTPUT FORMAT

### Compatibility

Within the same output format version, the compatibility is maintained, except
some scenarios. The following is a non-exhaustive list of changes that are not
considered as incompatible:

* **Adding new fields** - New fields will be added when needed. Reserving this
  helps Cargo evolve without bumping the format version too often.
* **Adding new values for enum-like fields** - Same as adding new fields. It
  keeps metadata evolving without stagnation.
* **Changing opaque representations** - The inner representations of some
  fields are implementation details. For example, fields related to
  "Source ID" are treated as opaque identifiers to differentiate packages or
  sources. Consumers shouldn't rely on those representations unless specified.

### JSON format

The JSON output has the following format:

The full example is in [cargo-metadata-command-example.js](../../../../assets/cargo/cargo-metadata-command-example.js), 295 lines.

Notes:

- For `"id"` field syntax, see [Package ID Specifications](../../cargo-reference/package-id-specifications.md) in the reference.

## Output Options

**`--no-deps`**

Output information only about the workspace members and don’t fetch
dependencies.

**`--format-version` *version***

Specify the version of the output format to use. Currently `1` is the only
possible value.

**`--filter-platform` *tuple***

This filters the `resolve` output to only include dependencies for the
given [target tuple](../../appendix-glossary/target-and-test-targets.md#target).
A literal `"host-tuple"` can be used, which will internally be substituted by the host’s target.
Without this flag, the resolve includes all targets.

Note that the dependencies listed in the “packages” array still includes all
dependencies. Each package definition is intended to be an unaltered
reproduction of the information within `Cargo.toml`.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Output JSON about the current package:

   ```
   cargo metadata --format-version=1
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-pkgid(1)](cargo-pkgid-command.md), [Package ID Specifications](../../cargo-reference/package-id-specifications.md), [JSON messages](../../cargo-reference/external-tools/json-messages-from-a-build.md#json-messages)

Source: [`cargo-metadata`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-metadata.html).
