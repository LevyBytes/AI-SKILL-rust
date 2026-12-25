# `clippy::implicit_saturating_sub` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.44.0.

Message: Perform saturating subtraction instead of implicitly checking lower bound of data type

## What it does

Checks for implicit saturating subtraction.

## Why is this bad?

Simplicity and readability. Instead we can easily use an builtin function.

## Example

```rust,no_run
# let end: u32 = 10;
# let start: u32 = 5;
let mut i: u32 = end - start;

if i != 0 {
    i -= 1;
}
```

Use instead:

```rust,no_run
# let end: u32 = 10;
# let start: u32 = 5;
let mut i: u32 = end - start;

i = i.saturating_sub(1);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`implicit_saturating_sub.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/implicit_saturating_sub.rs#L19).
