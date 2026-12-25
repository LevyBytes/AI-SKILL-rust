# `std::intrinsics::AtomicOrdering` enum

```rust
pub enum AtomicOrdering {
    Relaxed = 0,
    Release = 1,
    Acquire = 2,
    AcqRel = 3,
    SeqCst = 4,
}
```

`std::intrinsics::AtomicOrdering`, also `core::intrinsics::AtomicOrdering`. Nightly-only: `core_intrinsics`.

A type for atomic ordering parameters for intrinsics. This is a separate type from
`atomic::Ordering` so that we can make it `ConstParamTy` and fix the values used here without a
risk of leaking that to stable code.

## Trait implementations

```rust
impl Debug for AtomicOrdering
impl ConstParamTy_ for AtomicOrdering
impl StructuralPartialEq for AtomicOrdering
impl PartialEq for AtomicOrdering
impl Eq for AtomicOrdering
```

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L105).
