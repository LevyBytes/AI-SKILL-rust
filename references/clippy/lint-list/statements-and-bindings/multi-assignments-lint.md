# `clippy::multi_assignments` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.65.0.

Message: instead of using `a = b = c;` use `a = c; b = c;`

## What it does

Checks for nested assignments.

## Why is this bad?

While this is in most cases already a type mismatch,
the result of an assignment being `()` can throw off people coming from languages like python or C,
where such assignments return a copy of the assigned value.

## Example

```rust,no_run
# let (a, b);
a = b = 42;
```

Use instead:

```rust,no_run
# let (a, b);
b = 42;
a = b;
```

Source: [`multi_assignments.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/multi_assignments.rs#L5).
