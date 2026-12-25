# `clippy::inverted_saturating_sub` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.83.0.

Message: Check if a variable is smaller than another one and still subtract from it even if smaller

## What it does

Checks for comparisons between integers, followed by subtracting the greater value from the
lower one.

## Why is this bad?

This could result in an underflow and is most likely not what the user wants. If this was
intended to be a saturated subtraction, consider using the `saturating_sub` method directly.

## Example

```rust,no_run
let a = 12u32;
let b = 13u32;

let result = if a > b { b - a } else { 0 };
```

Use instead:

```rust,no_run
let a = 12u32;
let b = 13u32;

let result = a.saturating_sub(b);
```

Source: [`implicit_saturating_sub.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/implicit_saturating_sub.rs#L51).
