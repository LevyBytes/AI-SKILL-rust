# `clippy::swap_ptr_to_ref` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.63.0.

Message: call to `mem::swap` using pointer derived references

## What it does

Checks for calls to `core::mem::swap` where either parameter is derived from a pointer

## Why is this bad?

When at least one parameter to `swap` is derived from a pointer it may overlap with the
other. This would then lead to undefined behavior.

## Example

```rust,no_run
unsafe fn swap(x: &[*mut u32], y: &[*mut u32]) {
    for (&x, &y) in x.iter().zip(y) {
        core::mem::swap(&mut *x, &mut *y);
    }
}
```

Use instead:

```rust,no_run
unsafe fn swap(x: &[*mut u32], y: &[*mut u32]) {
    for (&x, &y) in x.iter().zip(y) {
        core::ptr::swap(x, y);
    }
}
```

Source: [`swap_ptr_to_ref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/swap_ptr_to_ref.rs#L9).
