# `NonNull`: `read`, `read_volatile` and `read_unaligned`

## `read`

```rust
pub const unsafe fn read(self) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

Reads the value from `self` without moving it. This leaves the
memory in `self` unchanged.

See [`ptr::read`](../read-function.md) for safety concerns and examples.

## `read_volatile`

```rust
pub unsafe fn read_volatile(self) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0.

Performs a volatile read of the value from `self` without moving it. This
leaves the memory in `self` unchanged.

Volatile operations are intended to act on I/O memory, and are guaranteed
to not be elided or reordered by the compiler across other volatile
operations.

See [`ptr::read_volatile`](../read-volatile-function.md) for safety concerns and examples.

## `read_unaligned`

```rust
pub const unsafe fn read_unaligned(self) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

Reads the value from `self` without moving it. This leaves the
memory in `self` unchanged.

Unlike `read`, the pointer may be unaligned.

See [`ptr::read_unaligned`](../read-unaligned-function.md) for safety concerns and examples.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L930).
