# `clippy::iter_nth` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `.iter().nth()` on a standard library type with O(1) element access

## What it does

Checks for usage of `.iter().nth()`/`.iter_mut().nth()` on standard library types that have
equivalent `.get()`/`.get_mut()` methods.

## Why is this bad?

`.get()` and `.get_mut()` are equivalent but more concise.

## Example

```rust,no_run
let some_vec = vec![0, 1, 2, 3];
let bad_vec = some_vec.iter().nth(3);
let bad_slice = &some_vec[..].iter().nth(3);
```

The correct use would be:

```rust,no_run
let some_vec = vec![0, 1, 2, 3];
let bad_vec = some_vec.get(3);
let bad_slice = &some_vec[..].get(3);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1414).
