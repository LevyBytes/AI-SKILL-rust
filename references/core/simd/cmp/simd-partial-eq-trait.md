# `SimdPartialEq` trait: `simd_eq` and `simd_ne`

```rust
pub trait SimdPartialEq
```

`std::simd::cmp::SimdPartialEq`, also `core::simd::cmp::SimdPartialEq`. Nightly-only: `portable_simd`.

Parallel `PartialEq`.

## `Mask`

```rust
type Mask
```

Required. Nightly-only: `portable_simd`.

The mask type returned by each comparison.

## `simd_eq`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn simd_eq(self, other: Self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Test if each element is equal to the corresponding element in `other`.

## `simd_ne`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn simd_ne(self, other: Self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Test if each element is not equal to the corresponding element in `other`.

Source: [`eq.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/cmp/eq.rs#L7).
