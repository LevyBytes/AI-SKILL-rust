# Volatile block intrinsics: `volatile_copy_nonoverlapping_memory`, `volatile_copy_memory` and `volatile_set_memory`

## `volatile_copy_nonoverlapping_memory`

```rust
pub unsafe fn volatile_copy_nonoverlapping_memory<T>(
    dst: *mut T,
    src: *const T,
    count: usize,
)
```

`std::intrinsics::volatile_copy_nonoverlapping_memory`, also `core::intrinsics::volatile_copy_nonoverlapping_memory`. Nightly-only: `core_intrinsics`.

Equivalent to the appropriate `llvm.memcpy.p0i8.0i8.*` intrinsic, with
a size of `count` * `size_of::<T>()` and an alignment of `align_of::<T>()`.

This intrinsic does not have a stable counterpart.

### Safety

The safety requirements are consistent with [`copy_nonoverlapping`](../../ptr/copy-nonoverlapping-function.md)
while the read and write behaviors are volatile,
which means it will not be optimized out unless `_count` or `size_of::<T>()` is equal to zero.

## `volatile_copy_memory`

```rust
pub unsafe fn volatile_copy_memory<T>(dst: *mut T, src: *const T, count: usize)
```

`std::intrinsics::volatile_copy_memory`, also `core::intrinsics::volatile_copy_memory`. Nightly-only: `core_intrinsics`.

Equivalent to the appropriate `llvm.memmove.p0i8.0i8.*` intrinsic, with
a size of `count * size_of::<T>()` and an alignment of `align_of::<T>()`.

The volatile parameter is set to `true`, so it will not be optimized out
unless size is equal to zero.

This intrinsic does not have a stable counterpart.

## `volatile_set_memory`

```rust
pub const unsafe fn volatile_set_memory<T>(dst: *mut T, val: u8, count: usize)
```

`std::intrinsics::volatile_set_memory`, also `core::intrinsics::volatile_set_memory`. Nightly-only: `core_intrinsics`.

Equivalent to the appropriate `llvm.memset.p0i8.*` intrinsic, with a
size of `count * size_of::<T>()` and an alignment of `align_of::<T>()`.

This intrinsic does not have a stable counterpart.

### Safety

The safety requirements are consistent with [`write_bytes`](../../ptr/write-bytes-function.md) while the write behavior is volatile,
which means it will not be optimized out unless `_count` or `size_of::<T>()` is equal to zero.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1049).
