# `[MaybeUninit<T>]`: `write_clone_of_slice`

```rust
pub fn write_clone_of_slice(&mut self, src: &[T]) -> &mut [T]
where
    T: Clone,
```

`impl<T> [MaybeUninit<T>]`. Stable since 1.93.0.

Clones the elements from `src` to `self`,
returning a mutable reference to the now initialized contents of `self`.
Any already initialized elements will not be dropped.

If `T` implements `Copy`, use [`write_copy_of_slice`](write-copy-of-slice.md) instead.

This is similar to [`slice::clone_from_slice`](../filling-and-copying/clone-from-slice.md) but does not drop existing elements.

## Panics

This function will panic if the two slices have different lengths, or if the implementation of `Clone` panics.

If there is a panic, the already cloned elements will be dropped.

## Examples

```rust
use std::mem::MaybeUninit;

let mut dst = [const { MaybeUninit::uninit() }; 5];
let src = ["wibbly", "wobbly", "timey", "wimey", "stuff"].map(|s| s.to_string());

let init = dst.write_clone_of_slice(&src);

assert_eq!(init, src);

# // Prevent leaks for Miri
# unsafe { std::ptr::drop_in_place(init); }
```

```rust
let mut vec = Vec::with_capacity(32);
let src = ["rust", "is", "a", "pretty", "cool", "language"].map(|s| s.to_string());

vec.spare_capacity_mut()[..src.len()].write_clone_of_slice(&src);

// SAFETY: we have just cloned all the elements of len into the spare capacity
// the first src.len() elements of the vec are valid now.
unsafe {
    vec.set_len(src.len());
}

assert_eq!(vec, src);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1223).
