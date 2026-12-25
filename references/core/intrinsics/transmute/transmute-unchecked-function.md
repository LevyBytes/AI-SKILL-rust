# `std::intrinsics::transmute_unchecked`: without the size check at compile time

```rust
pub const unsafe fn transmute_unchecked<Src, Dst>(src: Src) -> Dst
```

`std::intrinsics::transmute_unchecked`, also `core::intrinsics::transmute_unchecked`. Nightly-only: `core_intrinsics`.

Like [`transmute`](transmute-function.md), but even less checked at compile-time: rather than
giving an error for `size_of::<Src>() != size_of::<Dst>()`, it's
**Undefined Behavior** at runtime.

Prefer normal `transmute` where possible, for the extra checking, since
both do exactly the same thing at runtime, if they both compile.

This is not expected to ever be exposed directly to users, rather it
may eventually be exposed through some more-constrained API.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L936).
