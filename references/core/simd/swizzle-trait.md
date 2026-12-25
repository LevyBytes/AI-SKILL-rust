# `core::simd::Swizzle` trait: compile-time element rearrangement

```rust
pub trait Swizzle<const N: usize>
```

`std::simd::Swizzle`, also `core::simd::Swizzle`. Nightly-only: `portable_simd`.

Creates a vector from the elements of another vector.

## `INDEX`

```rust
const INDEX: [usize; N]
```

Required. Nightly-only: `portable_simd`.

Map from the elements of the input vector to the output vector.

## `swizzle`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
fn swizzle<T, const M: usize>(vector: Simd<T, M>) -> Simd<T, N>
where
    T: SimdElement,
```

Provided. Nightly-only: `portable_simd`.

Creates a new vector from the elements of `vector`.

Lane `i` of the output is `vector[Self::INDEX[i]]`.

## `concat_swizzle`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
fn concat_swizzle<T, const M: usize>(first: Simd<T, M>, second: Simd<T, M>) -> Simd<T, N>
where
    T: SimdElement,
```

Provided. Nightly-only: `portable_simd`.

Creates a new vector from the elements of `first` and `second`.

Lane `i` of the output is `concat[Self::INDEX[i]]`, where `concat` is the concatenation of
`first` and `second`.

## `swizzle_mask`

```rust
#[must_use = "method returns a new mask and does not mutate the original inputs"]
fn swizzle_mask<T, const M: usize>(mask: Mask<T, M>) -> Mask<T, N>
where
    T: MaskElement,
```

Provided. Nightly-only: `portable_simd`.

Creates a new mask from the elements of `mask`.

Element `i` of the output is `mask[Self::INDEX[i]]`.

## `concat_swizzle_mask`

```rust
#[must_use = "method returns a new mask and does not mutate the original inputs"]
fn concat_swizzle_mask<T, const M: usize>(
    first: Mask<T, M>,
    second: Mask<T, M>,
) -> Mask<T, N>
where
    T: MaskElement,
```

Provided. Nightly-only: `portable_simd`.

Creates a new mask from the elements of `first` and `second`.

Element `i` of the output is `concat[Self::INDEX[i]]`, where `concat` is the concatenation of
`first` and `second`.

Source: [`swizzle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle.rs#L73).
