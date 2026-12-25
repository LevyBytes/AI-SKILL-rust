# `clippy::mixed_read_write_in_expression` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: whether a variable read occurs before a write depends on sub-expression evaluation order

## What it does

Checks for a read and a write to the same variable where
whether the read occurs before or after the write depends on the evaluation
order of sub-expressions.

## Why restrict this?

While [the evaluation order of sub-expressions](../../../language/statements-and-expressions/expressions/evaluation-order-of-operands.md#evaluation-order-of-operands) is fully specified in Rust,
it still may be confusing to read an expression where the evaluation order
affects its behavior.

## Known problems

Code which intentionally depends on the evaluation
order, or which is correct for any evaluation order.

## Example

```rust,no_run
let mut x = 0;

let a = {
    x = 1;
    1
} + x;
// Unclear whether a is 1 or 2.
```

Use instead:

```rust,no_run
# let mut x = 0;
let tmp = {
    x = 1;
    1
};
let a = tmp + x;
```

## Past names

- `clippy::eval_order_dependence`

Source: [`mixed_read_write_in_expression.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mixed_read_write_in_expression.rs#L38).
