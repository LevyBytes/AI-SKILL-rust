# `SimdPartialOrd` trait: `simd_lt`, `simd_le`, `simd_gt` and `simd_ge`

```rust
pub trait SimdPartialOrd: SimdPartialEq
```

`std::simd::cmp::SimdPartialOrd`, also `core::simd::cmp::SimdPartialOrd`. Nightly-only: `portable_simd`.

Parallel `PartialOrd`.

## `simd_lt`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn simd_lt(self, other: Self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Test if each element is less than the corresponding element in `other`.

## `simd_le`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn simd_le(self, other: Self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Test if each element is less than or equal to the corresponding element in `other`.

## `simd_gt`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn simd_gt(self, other: Self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Test if each element is greater than the corresponding element in `other`.

## `simd_ge`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn simd_ge(self, other: Self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Test if each element is greater than or equal to the corresponding element in `other`.

Source: [`ord.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/cmp/ord.rs#L8).
