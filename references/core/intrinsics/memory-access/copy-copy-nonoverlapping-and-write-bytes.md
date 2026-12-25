# `intrinsics::copy`, `copy_nonoverlapping` and `write_bytes`: aliases of the `ptr` functions

## `copy`

```rust
pub const unsafe fn copy<T>(src: *const T, dst: *mut T, count: usize)
```

`std::intrinsics::copy`, also `core::intrinsics::copy`. Stable since 1.0.0; const since 1.83.0. Deprecated: import this function via the `ptr` module instead.

This is an accidentally-stable alias to [`ptr::copy`](../../ptr/copy-function.md); use that instead.

## `copy_nonoverlapping`

```rust
pub const unsafe fn copy_nonoverlapping<T>(src: *const T, dst: *mut T, count: usize)
```

`std::intrinsics::copy_nonoverlapping`, also `core::intrinsics::copy_nonoverlapping`. Stable since 1.0.0; const since 1.83.0. Deprecated: import this function via the `ptr` module instead.

This is an accidentally-stable alias to [`ptr::copy_nonoverlapping`](../../ptr/copy-nonoverlapping-function.md); use that instead.

## `write_bytes`

```rust
pub const unsafe fn write_bytes<T>(dst: *mut T, val: u8, count: usize)
```

`std::intrinsics::write_bytes`, also `core::intrinsics::write_bytes`. Stable since 1.0.0; const since 1.83.0. Deprecated: import this function via the `ptr` module instead.

This is an accidentally-stable alias to [`ptr::write_bytes`](../../ptr/write-bytes-function.md); use that instead.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3259).
