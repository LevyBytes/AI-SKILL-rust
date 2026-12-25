# `*mut T`: `write` and `write_unaligned`

## `write`

```rust
pub const unsafe fn write(self, val: T)
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.83.0.

Overwrites a memory location with the given value without reading or
dropping the old value.

See [`ptr::write`](../../../ptr/write-function.md) for safety concerns and examples.

## `write_unaligned`

```rust
pub const unsafe fn write_unaligned(self, val: T)
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.83.0.

Overwrites a memory location with the given value without reading or
dropping the old value.

Unlike `write`, the pointer may be unaligned.

See [`ptr::write_unaligned`](../../../ptr/write-unaligned-function.md) for safety concerns and examples.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L1399).
