# Volatile access intrinsics: `volatile_load`, `volatile_store` and their unaligned forms

## `volatile_load`

```rust
pub const unsafe fn volatile_load<T>(src: *const T) -> T
```

`std::intrinsics::volatile_load`, also `core::intrinsics::volatile_load`. Nightly-only: `core_intrinsics`.

Performs a volatile load from the `src` pointer.

The stabilized version of this intrinsic is [`core::ptr::read_volatile`](../../ptr/read-volatile-function.md).

## `volatile_store`

```rust
pub const unsafe fn volatile_store<T>(dst: *mut T, val: T)
```

`std::intrinsics::volatile_store`, also `core::intrinsics::volatile_store`. Nightly-only: `core_intrinsics`.

Performs a volatile store to the `dst` pointer.

The stabilized version of this intrinsic is [`core::ptr::write_volatile`](../../ptr/write-volatile-function.md).

## `unaligned_volatile_load`

```rust
pub unsafe fn unaligned_volatile_load<T>(src: *const T) -> T
```

`std::intrinsics::unaligned_volatile_load`, also `core::intrinsics::unaligned_volatile_load`. Nightly-only: `core_intrinsics`.

Performs a volatile load from the `src` pointer
The pointer is not required to be aligned.

This intrinsic does not have a stable counterpart.

## `unaligned_volatile_store`

```rust
pub unsafe fn unaligned_volatile_store<T>(dst: *mut T, val: T)
```

`std::intrinsics::unaligned_volatile_store`, also `core::intrinsics::unaligned_volatile_store`. Nightly-only: `core_intrinsics`.

Performs a volatile store to the `dst` pointer.
The pointer is not required to be aligned.

This intrinsic does not have a stable counterpart.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1079).
