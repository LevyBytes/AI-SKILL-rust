# `std::intrinsics::ptr_mask`: clearing address bits

```rust
pub fn ptr_mask<T>(ptr: *const T, mask: usize) -> *const T
```

`std::intrinsics::ptr_mask`, also `core::intrinsics::ptr_mask`. Nightly-only: `core_intrinsics`.

Masks out bits of the pointer according to a mask.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

Consider using [`pointer::mask`](../../primitive-types/pointer-type/address-and-alignment/mask.md) instead.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1034).
