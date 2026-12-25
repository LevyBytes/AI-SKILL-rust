# Pointer distance intrinsics: `ptr_offset_from` and `ptr_offset_from_unsigned`

## `ptr_offset_from`

```rust
pub const unsafe fn ptr_offset_from<T>(ptr: *const T, base: *const T) -> isize
```

`std::intrinsics::ptr_offset_from`, also `core::intrinsics::ptr_offset_from`. Nightly-only: `core_intrinsics`.

See documentation of `<*const T>::offset_from` for details.

## `ptr_offset_from_unsigned`

```rust
pub const unsafe fn ptr_offset_from_unsigned<T>(ptr: *const T, base: *const T) -> usize
```

`std::intrinsics::ptr_offset_from_unsigned`, also `core::intrinsics::ptr_offset_from_unsigned`. Nightly-only: `core_intrinsics`.

See documentation of `<*const T>::offset_from_unsigned` for details.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2385).
