# `NonNull`: `copy_to`, `copy_from` and their nonoverlapping forms

## `copy_to`

```rust
pub const unsafe fn copy_to(self, dest: NonNull<T>, count: usize)
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.83.0.

Copies `count * size_of::<T>()` bytes from `self` to `dest`. The source
and destination may overlap.

NOTE: this has the *same* argument order as [`ptr::copy`](../copy-function.md).

See [`ptr::copy`](../copy-function.md) for safety concerns and examples.

## `copy_to_nonoverlapping`

```rust
pub const unsafe fn copy_to_nonoverlapping(self, dest: NonNull<T>, count: usize)
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.83.0.

Copies `count * size_of::<T>()` bytes from `self` to `dest`. The source
and destination may *not* overlap.

NOTE: this has the *same* argument order as [`ptr::copy_nonoverlapping`](../copy-nonoverlapping-function.md).

See [`ptr::copy_nonoverlapping`](../copy-nonoverlapping-function.md) for safety concerns and examples.

## `copy_from`

```rust
pub const unsafe fn copy_from(self, src: NonNull<T>, count: usize)
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.83.0.

Copies `count * size_of::<T>()` bytes from `src` to `self`. The source
and destination may overlap.

NOTE: this has the *opposite* argument order of [`ptr::copy`](../copy-function.md).

See [`ptr::copy`](../copy-function.md) for safety concerns and examples.

## `copy_from_nonoverlapping`

```rust
pub const unsafe fn copy_from_nonoverlapping(self, src: NonNull<T>, count: usize)
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.83.0.

Copies `count * size_of::<T>()` bytes from `src` to `self`. The source
and destination may *not* overlap.

NOTE: this has the *opposite* argument order of [`ptr::copy_nonoverlapping`](../copy-nonoverlapping-function.md).

See [`ptr::copy_nonoverlapping`](../copy-nonoverlapping-function.md) for safety concerns and examples.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L991).
