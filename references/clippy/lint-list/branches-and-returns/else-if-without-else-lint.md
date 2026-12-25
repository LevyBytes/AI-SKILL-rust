# `clippy::else_if_without_else` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: `if` expression with an `else if`, but without a final `else` branch

## What it does

Checks for usage of if expressions with an `else if` branch,
but without a final `else` branch.

## Why restrict this?

Some coding guidelines require this (e.g., MISRA-C:2004 Rule 14.10).

## Example

```rust,no_run
# fn a() {}
# fn b() {}
# let x: i32 = 1;
if x.is_positive() {
    a();
} else if x.is_negative() {
    b();
}
```

Use instead:

```rust,no_run
# fn a() {}
# fn b() {}
# let x: i32 = 1;
if x.is_positive() {
    a();
} else if x.is_negative() {
    b();
} else {
    // We don't care about zero.
}
```

Source: [`else_if_without_else.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/else_if_without_else.rs#L5).
