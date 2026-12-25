# `clippy::int_plus_one` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: instead of using `x >= y + 1`, use `x > y`

## What it does

Checks for usage of `x >= y + 1` or `x - 1 >= y` (and `<=`) in a block

## Why is this bad?

Readability -- better to use `> y` instead of `>= y + 1`.

## Example

```rust,no_run
# let x = 1;
# let y = 1;
if x >= y + 1 {}
```

Use instead:

```rust,no_run
# let x = 1;
# let y = 1;
if x > y {}
```

Source: [`int_plus_one.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/int_plus_one.rs#L9).
