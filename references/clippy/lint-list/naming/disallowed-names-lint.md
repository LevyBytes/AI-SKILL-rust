# `clippy::disallowed_names` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: usage of a disallowed/placeholder name

## What it does

Checks for usage of disallowed names for variables, such
as `foo`.

## Why is this bad?

These names are usually placeholder names and should be
avoided.

## Example

```rust,no_run
let foo = 3.14;
```

## Past names

- `clippy::blacklisted_name`

## Configuration

- [`disallowed-names`](../../configuration/lint-configuration/naming/short-forbidden-and-non-latin-names.md#disallowed-names): The list of disallowed names to lint about. NB: `bar` is not here since it has legitimate uses. The value `".."` can be used as part of the list to indicate that the configured values should be appended to the default configuration of Clippy. By default, any configuration will replace the default value. (default: `["foo", "baz", "quux"]`)

Source: [`disallowed_names.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/disallowed_names.rs#L9).
