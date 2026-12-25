# `std::intrinsics::offset`: in-bounds pointer arithmetic

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn offset<Ptr: BuiltinDeref, Delta>(dst: Ptr, offset: Delta) -> Ptr
```

`std::intrinsics::offset`, also `core::intrinsics::offset`. Nightly-only: `core_intrinsics`.

Calculates the offset from a pointer.

This is implemented as an intrinsic to avoid converting to and from an
integer, since the conversion would throw away aliasing information.

This can only be used with `Ptr` as a raw pointer type (`*mut` or `*const`)
to a `Sized` pointee and with `Delta` as `usize` or `isize`.  Any other
instantiations may arbitrarily misbehave, and that's *not* a compiler bug.

## Safety

If the computed offset is non-zero, then both the starting and resulting pointer must be
either in bounds or at the end of an allocation. If either pointer is out
of bounds or arithmetic overflow occurs then this operation is undefined behavior.

The stabilized version of this intrinsic is [`pointer::offset`](../../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L977).
