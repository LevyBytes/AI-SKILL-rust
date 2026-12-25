# `clippy::unseparated_literal_suffix` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: literals whose suffix is not separated by an underscore

## What it does

Warns if literal suffixes are not separated by an
underscore.
To enforce unseparated literal suffix style,
see the `separated_literal_suffix` lint.

## Why restrict this?

Suffix style should be consistent.

## Example

```rust,no_run
# let _ =
123832i32
# ;
```

Use instead:

```rust,no_run
# let _ =
123832_i32
# ;
```

Source: [`misc_early/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc_early/mod.rs#L236).
