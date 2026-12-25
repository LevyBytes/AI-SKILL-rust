# `clippy::manual_saturating_arithmetic` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.39.0.

Message: `.checked_add/sub(x).unwrap_or(MAX/MIN)`

## What it does

Checks for `.checked_add/sub(x).unwrap_or(MAX/MIN)`.

## Why is this bad?

These can be written simply with `saturating_add/sub` methods.

## Example

```rust,no_run
# let y: u32 = 0;
# let x: u32 = 100;
let add = x.checked_add(y).unwrap_or(u32::MAX);
let sub = x.checked_sub(y).unwrap_or(u32::MIN);
```

can be written using dedicated methods for saturating addition/subtraction as:

```rust,no_run
# let y: u32 = 0;
# let x: u32 = 100;
let add = x.saturating_add(y);
let sub = x.saturating_sub(y);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2069).
