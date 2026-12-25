# `clippy::separated_literal_suffix` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.58.0.

Message: literals whose suffix is separated by an underscore

## What it does

Warns if literal suffixes are separated by an underscore.
To enforce separated literal suffix style,
see the `unseparated_literal_suffix` lint.

## Why restrict this?

Suffix style should be consistent.

## Example

```rust,no_run
# let _ =
123832_i32
# ;
```

Use instead:

```rust,no_run
# let _ =
123832i32
# ;
```

Source: [`misc_early/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc_early/mod.rs#L126).
