# `clippy::fn_to_numeric_cast_with_truncation` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: casting a function pointer to a numeric type not wide enough to store the address

## What it does

Checks for casts of a function pointer to a numeric type not wide enough to
store an address.

## Why is this bad?

Such a cast discards some bits of the function's address. If this is intended, it would be more
clearly expressed by casting to `usize` first, then casting the `usize` to the intended type (with
a comment) to perform the truncation.

## Example

```rust,no_run
fn fn1() -> i16 {
    1
};
let _ = fn1 as i32;
```

Use instead:

```rust,no_run
// Cast to usize first, then comment with the reason for the truncation
fn fn1() -> i16 {
    1
};
let fn_ptr = fn1 as usize;
let fn_ptr_truncated = fn_ptr as i32;
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L614).
