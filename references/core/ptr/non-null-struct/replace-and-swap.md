# `NonNull`: `replace` and `swap`

## `replace`

```rust
pub const unsafe fn replace(self, src: T) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.88.0.

Replaces the value at `self` with `src`, returning the old
value, without dropping either.

See [`ptr::replace`](../replace-function.md) for safety concerns and examples.

## `swap`

```rust
pub const unsafe fn swap(self, with: NonNull<T>)
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.85.0.

Swaps the values at two mutable locations of the same type, without
deinitializing either. They may overlap, unlike `mem::swap` which is
otherwise equivalent.

See [`ptr::swap`](../swap-function.md) for safety concerns and examples.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1162).
