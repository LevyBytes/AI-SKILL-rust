# `clippy::neg_cmp_op_on_partial_ord` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: The use of negated comparison operators on partially ordered types may produce confusing code.

## What it does

Checks for the usage of negated comparison operators on types which only implement
`PartialOrd` (e.g., `f64`).

## Why is this bad?

These operators make it easy to forget that the underlying types actually allow not only three
potential Orderings (Less, Equal, Greater) but also a fourth one (Uncomparable). This is
especially easy to miss if the operator based comparison result is negated.

## Example

```rust,no_run
let a = 1.0;
let b = f64::NAN;

let not_less_or_equal = !(a <= b);
```

Use instead:

```rust,no_run
use std::cmp::Ordering;
# let a = 1.0;
# let b = f64::NAN;

let _not_less_or_equal = match a.partial_cmp(&b) {
    None | Some(Ordering::Greater) => true,
    _ => false,
};
```

Source: [`neg_cmp_op_on_partial_ord.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/neg_cmp_op_on_partial_ord.rs#L7).
