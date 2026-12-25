# `clippy::assign_op_pattern` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: assigning the result of an operation on a variable to that same variable

## What it does

Checks for `a = a op b` or `a = b commutative_op a`
patterns.

## Why is this bad?

These can be written as the shorter `a op= b`.

## Known problems

While forbidden by the spec, `OpAssign` traits may have
implementations that differ from the regular `Op` impl.

## Example

```rust,no_run
let mut a = 5;
let b = 0;
// ...

a = a + b;
```

Use instead:

```rust,no_run
let mut a = 5;
let b = 0;
// ...

a += b;
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L106).
