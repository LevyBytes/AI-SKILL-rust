# `[MaybeUninit<T>]`: `write_copy_of_slice`

```rust
pub const fn write_copy_of_slice(&mut self, src: &[T]) -> &mut [T]
where
    T: Copy,
```

`impl<T> [MaybeUninit<T>]`. Stable since 1.93.0; const since 1.93.0.

Copies the elements from `src` to `self`,
returning a mutable reference to the now initialized contents of `self`.

If `T` does not implement `Copy`, use [`write_clone_of_slice`](write-clone-of-slice.md) instead.

This is similar to [`slice::copy_from_slice`](../filling-and-copying/copy-from-slice.md).

## Panics

This function will panic if the two slices have different lengths.

## Examples

```rust
use std::mem::MaybeUninit;

let mut dst = [MaybeUninit::uninit(); 32];
let src = [0; 32];

let init = dst.write_copy_of_slice(&src);

assert_eq!(init, src);
```

```rust
let mut vec = Vec::with_capacity(32);
let src = [0; 16];

vec.spare_capacity_mut()[..src.len()].write_copy_of_slice(&src);

// SAFETY: we have just copied all the elements of len into the spare capacity
// the first src.len() elements of the vec are valid now.
unsafe {
    vec.set_len(src.len());
}

assert_eq!(vec, src);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1163).
