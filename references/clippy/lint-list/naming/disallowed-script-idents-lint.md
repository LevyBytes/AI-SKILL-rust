# `clippy::disallowed_script_idents` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.55.0.

Message: usage of non-allowed Unicode scripts

## What it does

Checks for usage of unicode scripts other than those explicitly allowed
by the lint config.

This lint doesn't take into account non-text scripts such as `Unknown` and `Linear_A`.
It also ignores the `Common` script type.
While configuring, be sure to use official script name [aliases](http://www.unicode.org/reports/tr24/tr24-31.html#Script_Value_Aliases) from
[the list of supported scripts](https://www.unicode.org/iso15924/iso15924-codes.html).

See also: [`non_ascii_idents`](../../../compiler/lint-list/names-and-imports/non-ascii-idents-lint.md).

## Why restrict this?

It may be not desired to have many different scripts for
identifiers in the codebase.

Note that if you only want to allow typical English, you might want to use
built-in [`non_ascii_idents`](../../../compiler/lint-list/names-and-imports/non-ascii-idents-lint.md) lint instead.

## Example

```rust,no_run
// Assuming that `clippy.toml` contains the following line:
// allowed-scripts = ["Latin", "Cyrillic"]
let counter = 10; // OK, latin is allowed.
let счётчик = 10; // OK, cyrillic is allowed.
let zähler = 10; // OK, it's still latin.
let カウンタ = 10; // Will spawn the lint.
```

## Configuration

- [`allowed-scripts`](../../configuration/lint-configuration/naming/short-forbidden-and-non-latin-names.md#allowed-scripts): The list of unicode scripts allowed to be used in the scope. (default: `["Latin"]`)

Source: [`disallowed_script_idents.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/disallowed_script_idents.rs#L8).
