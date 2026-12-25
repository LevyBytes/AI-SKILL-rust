# `clippy::as_ptr_cast_mut` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.66.0.

Message: casting the result of the `&self`-taking `as_ptr` to a mutable pointer

## What it does

Checks for the result of a `&self`-taking `as_ptr` being cast to a mutable pointer.

## Why is this bad?

Since `as_ptr` takes a `&self`, the pointer won't have write permissions unless interior
mutability is used, making it unlikely that having it as a mutable pointer is correct.

## Example

```rust,no_run
let mut vec = Vec::<u8>::with_capacity(1);
let ptr = vec.as_ptr() as *mut u8;
unsafe { ptr.write(4) }; // UNDEFINED BEHAVIOUR
```

Use instead:

```rust,no_run
let mut vec = Vec::<u8>::with_capacity(1);
let ptr = vec.as_mut_ptr();
unsafe { ptr.write(4) };
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L63).
