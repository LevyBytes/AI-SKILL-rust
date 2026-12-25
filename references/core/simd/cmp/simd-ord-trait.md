# `SimdOrd` trait: `simd_max`, `simd_min` and `simd_clamp`

```rust
pub trait SimdOrd: SimdPartialOrd
```

`std::simd::cmp::SimdOrd`, also `core::simd::cmp::SimdOrd`. Nightly-only: `portable_simd`.

Parallel `Ord`.

## `simd_max`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn simd_max(self, other: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the element-wise maximum with `other`.

## `simd_min`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn simd_min(self, other: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the element-wise minimum with `other`.

## `simd_clamp`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn simd_clamp(self, min: Self, max: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Restrict each element to a certain interval.

For each element, returns `max` if `self` is greater than `max`, and `min` if `self` is
less than `min`. Otherwise returns `self`.

### Panics

Panics if `min > max` on any element.

Source: [`ord.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/cmp/ord.rs#L27).
