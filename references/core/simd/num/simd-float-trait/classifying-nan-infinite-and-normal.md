# `SimdFloat`: `is_nan`, `is_infinite`, `is_finite`, `is_subnormal` and `is_normal`

## `is_nan`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn is_nan(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns true for each element if its value is `NaN`.

## `is_infinite`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn is_infinite(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns true for each element if its value is positive infinity or negative infinity.

## `is_finite`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn is_finite(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns true for each element if its value is neither infinite nor `NaN`.

## `is_subnormal`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn is_subnormal(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns true for each element if its value is subnormal.

## `is_normal`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn is_normal(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns true for each element if its value is neither zero, infinite,
subnormal, nor `NaN`.

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L103).
