# `clippy::unnecessary_min_or_max` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.81.0.

Message: using 'min()/max()' when there is no need for it

## What it does

Checks for unnecessary calls to `min()` or `max()` in the following cases

- Either both side is constant
- One side is clearly larger than the other, like i32::MIN and an i32 variable

## Why is this bad?

In the aforementioned cases it is not necessary to call `min()` or `max()`
to compare values, it may even cause confusion.

## Example

```rust,no_run
let _ = 0.min(7_u32);
```

Use instead:

```rust,no_run
let _ = 0;
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4545).
