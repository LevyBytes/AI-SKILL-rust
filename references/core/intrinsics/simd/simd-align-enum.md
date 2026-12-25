# `core::intrinsics::simd::SimdAlign` enum

```rust
pub enum SimdAlign {
    Unaligned = 0,
    Element = 1,
    Vector = 2,
}
```

`std::intrinsics::simd::SimdAlign`, also `core::intrinsics::simd::SimdAlign`. Nightly-only: `core_intrinsics`.

A type for alignment options for SIMD masked load/store intrinsics.

## Variants

- **`Unaligned`**: No alignment requirements on the pointer
- **`Element`**: The pointer must be aligned to the element type of the SIMD vector
- **`Vector`**: The pointer must be aligned to the SIMD vector type

## Trait implementations

```rust
impl Debug for SimdAlign
impl ConstParamTy_ for SimdAlign
impl StructuralPartialEq for SimdAlign
impl PartialEq for SimdAlign
impl Eq for SimdAlign
```

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L408).
