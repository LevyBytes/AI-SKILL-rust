# `core::simd::SimdElement`: types a vector can hold

```rust
pub unsafe trait SimdElement: Copy
```

`std::simd::SimdElement`, also `core::simd::SimdElement`. Nightly-only: `portable_simd`.

Marker trait for types that may be used as SIMD vector elements.

## Safety

This trait, when implemented, asserts the compiler can monomorphize
`#[repr(simd)]` structs with the marked type as an element.
Strictly, it is valid to impl if the vector will not be miscompiled.
Practically, it is user-unfriendly to impl it if the vector won't compile,
even when no soundness guarantees are broken by allowing the user to try.

## `Mask`

```rust
type Mask: MaskElement
```

Required. Nightly-only: `portable_simd`.

The mask element type corresponding to this element type.

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L1069).
