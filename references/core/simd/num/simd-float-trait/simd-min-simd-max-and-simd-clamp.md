# `SimdFloat`: `simd_min`, `simd_max` and `simd_clamp`

## `simd_min`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn simd_min(self, other: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the minimum of each element.

If one of the values is `NAN`, then the other value is returned.

## `simd_max`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn simd_max(self, other: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the maximum of each element.

If one of the values is `NAN`, then the other value is returned.

## `simd_clamp`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn simd_clamp(self, min: Self, max: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Restrict each element to a certain interval unless it is NaN.

For each element in `self`, returns the corresponding element in `max` if the element is
greater than `max`, and the corresponding element in `min` if the element is less
than `min`.  Otherwise returns the element in `self`.

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L140).
