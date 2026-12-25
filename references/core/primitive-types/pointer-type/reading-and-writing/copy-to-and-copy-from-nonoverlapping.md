# `pointer`: `copy_to_nonoverlapping` and `copy_from_nonoverlapping`

## `copy_to_nonoverlapping` for `*const T`

```rust
pub const unsafe fn copy_to_nonoverlapping(self, dest: *mut T, count: usize)
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.26.0; const since 1.83.0.

Copies `count * size_of::<T>()` bytes from `self` to `dest`. The source
and destination may *not* overlap.

NOTE: this has the *same* argument order as [`ptr::copy_nonoverlapping`](../../../ptr/copy-nonoverlapping-function.md).

See [`ptr::copy_nonoverlapping`](../../../ptr/copy-nonoverlapping-function.md) for safety concerns and examples.

## `copy_to_nonoverlapping` for `*mut T`

```rust
pub const unsafe fn copy_to_nonoverlapping(self, dest: *mut T, count: usize)
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.83.0.

Copies `count * size_of::<T>()` bytes from `self` to `dest`. The source
and destination may *not* overlap.

NOTE: this has the *same* argument order as [`ptr::copy_nonoverlapping`](../../../ptr/copy-nonoverlapping-function.md).

See [`ptr::copy_nonoverlapping`](../../../ptr/copy-nonoverlapping-function.md) for safety concerns and examples.

## `copy_from_nonoverlapping`

```rust
pub const unsafe fn copy_from_nonoverlapping(self, src: *const T, count: usize)
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.83.0.

Copies `count * size_of::<T>()` bytes from `src` to `self`. The source
and destination may *not* overlap.

NOTE: this has the *opposite* argument order of [`ptr::copy_nonoverlapping`](../../../ptr/copy-nonoverlapping-function.md).

See [`ptr::copy_nonoverlapping`](../../../ptr/copy-nonoverlapping-function.md) for safety concerns and examples.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1231), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
