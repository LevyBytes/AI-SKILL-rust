# `clippy::inconsistent_digit_grouping` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: integer literals with digits grouped inconsistently

## What it does

Warns if an integral or floating-point constant is
grouped inconsistently with underscores.

## Why is this bad?

Readers may incorrectly interpret inconsistently
grouped digits.

## Example

```rust,no_run
# let _: u64 =
618_64_9189_73_511
# ;
```

Use instead:

```rust,no_run
# let _: u64 =
61_864_918_973_511
# ;
```

Source: [`literal_representation.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/literal_representation.rs#L32).
