# `clippy::field_reassign_with_default` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.49.0.

Message: binding initialized with Default should have its fields set in the initializer

## What it does

Checks for immediate reassignment of fields initialized
with Default::default().

## Why is this bad?

It's more idiomatic to use the [functional update syntax](../../../language/statements-and-expressions/expressions/field-values-and-functional-update-syntax.md#functional-update-syntax).

## Known problems

Assignments to patterns that are of tuple type are not linted.

## Example

```rust,no_run
# #[derive(Default)]
# struct A { i: i32 }
let mut a: A = Default::default();
a.i = 42;
```

Use instead:

```rust,no_run
# #[derive(Default)]
# struct A { i: i32 }
let a = A {
    i: 42,
    .. Default::default()
};
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/default.rs#L37).
