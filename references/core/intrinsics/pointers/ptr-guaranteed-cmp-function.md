# `std::intrinsics::ptr_guaranteed_cmp`: comparing pointers at compile time

```rust
pub const fn ptr_guaranteed_cmp<T>(ptr: *const T, other: *const T) -> u8
```

`std::intrinsics::ptr_guaranteed_cmp`, also `core::intrinsics::ptr_guaranteed_cmp`. Nightly-only: `core_intrinsics`.

See documentation of `<*const T>::guaranteed_eq` for details.
Returns `2` if the result is unknown.
Returns `1` if the pointers are guaranteed equal.
Returns `0` if the pointers are guaranteed inequal.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2402).
