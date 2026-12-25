# `*mut T`: `replace` and `swap`

## `replace`

```rust
pub const unsafe fn replace(self, src: T) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.88.0.

Replaces the value at `self` with `src`, returning the old
value, without dropping either.

See [`ptr::replace`](../../../ptr/replace-function.md) for safety concerns and examples.

## `swap`

```rust
pub const unsafe fn swap(self, with: *mut T)
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.85.0.

Swaps the values at two mutable locations of the same type, without
deinitializing either. They may overlap, unlike `mem::swap` which is
otherwise equivalent.

See [`ptr::swap`](../../../ptr/swap-function.md) for safety concerns and examples.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L1477).
