# `clippy::useless_asref` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: using `as_ref` where the types before and after the call are the same

## What it does

Checks for usage of `.as_ref()` or `.as_mut()` where the
types before and after the call are the same.

## Why is this bad?

The call is unnecessary.

## Example

```rust,no_run
# fn do_stuff(x: &[i32]) {}
let x: &[i32] = &[1, 2, 3, 4, 5];
do_stuff(x.as_ref());
```

The correct use would be:

```rust,no_run
# fn do_stuff(x: &[i32]) {}
let x: &[i32] = &[1, 2, 3, 4, 5];
do_stuff(x);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4801).
