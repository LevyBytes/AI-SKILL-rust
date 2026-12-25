# `clippy::bool_to_int_with_if` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.65.0.

Message: using if to convert bool to int

## What it does

Instead of using an if statement to convert a bool to an int,
this lint suggests using a `from()` function or an `as` coercion.

## Why is this bad?

Coercion or `from()` is another way to convert bool to a number.
Both methods are guaranteed to return 1 for true, and 0 for false.

See https://doc.rust-lang.org/std/primitive.bool.html#impl-From%3Cbool%3E

## Example

```rust,no_run
# let condition = false;
if condition {
    1_i64
} else {
    0
};
```

Use instead:

```rust,no_run
# let condition = false;
i64::from(condition);
```

or

```rust,no_run
# let condition = false;
condition as i64;
```

Source: [`bool_to_int_with_if.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/bool_to_int_with_if.rs#L9).
