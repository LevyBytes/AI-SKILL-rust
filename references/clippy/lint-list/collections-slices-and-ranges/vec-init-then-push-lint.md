# `clippy::vec_init_then_push` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.51.0.

Message: `push` immediately after `Vec` creation

## What it does

Checks for calls to `push` immediately after creating a new `Vec`.

If the `Vec` is created using `with_capacity` this will only lint if the capacity is a
constant and the number of pushes is greater than or equal to the initial capacity.

If the `Vec` is extended after the initial sequence of pushes and it was default initialized
then this will only lint after there were at least four pushes. This number may change in
the future.

## Why is this bad?

The `vec![]` macro is both more performant and easier to read than
multiple `push` calls.

## Example

```rust,no_run
let mut v = Vec::new();
v.push(0);
v.push(1);
v.push(2);
```

Use instead:

```rust,no_run
let v = vec![0, 1, 2];
```

Source: [`vec_init_then_push.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/vec_init_then_push.rs#L14).
