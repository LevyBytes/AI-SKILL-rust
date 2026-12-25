# `NonNull`: `write`, `write_bytes`, `write_volatile` and `write_unaligned`

## `write`

```rust
pub const unsafe fn write(self, val: T)
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.83.0.

Overwrites a memory location with the given value without reading or
dropping the old value.

See [`ptr::write`](../write-function.md) for safety concerns and examples.

## `write_bytes`

```rust
pub const unsafe fn write_bytes(self, val: u8, count: usize)
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.83.0.

Invokes memset on the specified pointer, setting `count * size_of::<T>()`
bytes of memory starting at `self` to `val`.

See [`ptr::write_bytes`](../write-bytes-function.md) for safety concerns and examples.

## `write_volatile`

```rust
pub unsafe fn write_volatile(self, val: T)
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0.

Performs a volatile write of a memory location with the given value without
reading or dropping the old value.

[Volatile operations are not elided or reordered](read-methods.md#read_volatile).

See [`ptr::write_volatile`](../write-volatile-function.md) for safety concerns and examples.

## `write_unaligned`

```rust
pub const unsafe fn write_unaligned(self, val: T)
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.83.0.

Overwrites a memory location with the given value without reading or
dropping the old value.

Unlike `write`, the pointer may be unaligned.

See [`ptr::write_unaligned`](../write-unaligned-function.md) for safety concerns and examples.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1085).
