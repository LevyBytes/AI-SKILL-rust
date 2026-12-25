# `std::intrinsics::arith_offset`: wrapping pointer arithmetic

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn arith_offset<T>(dst: *const T, offset: isize) -> *const T
```

`std::intrinsics::arith_offset`, also `core::intrinsics::arith_offset`. Nightly-only: `core_intrinsics`.

Calculates the offset from a pointer, potentially wrapping.

This is implemented as an intrinsic to avoid converting to and from an
integer, since the conversion inhibits certain optimizations.

## Safety

Unlike the `offset` intrinsic, this intrinsic does not restrict the
resulting pointer to point into or at the end of an allocated
object, and it wraps with two's complement arithmetic. The resulting
value is not necessarily valid to be used to actually access memory.

The stabilized version of this intrinsic is [`pointer::wrapping_offset`](../../primitive-types/pointer-type/arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L996).
