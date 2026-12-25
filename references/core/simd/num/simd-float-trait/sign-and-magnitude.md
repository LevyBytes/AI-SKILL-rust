# `SimdFloat`: `abs`, `signum`, `copysign`, `is_sign_positive` and `is_sign_negative`

## `abs`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn abs(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Produces a vector where every element has the absolute value of the
equivalently-indexed element in `self`.

## `signum`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn signum(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Replaces each element with a number that represents its sign.

* `1.0` if the number is positive, `+0.0`, or `INFINITY`
* `-1.0` if the number is negative, `-0.0`, or `NEG_INFINITY`
* `NAN` if the number is `NAN`

## `copysign`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn copysign(self, sign: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns each element with the magnitude of `self` and the sign of `sign`.

For any element containing a `NAN`, a `NAN` with the sign of `sign` is returned.

## `is_sign_positive`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn is_sign_positive(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns true for each element if it has a positive sign, including
`+0.0`, `NaN`s with positive sign bit and positive infinity.

## `is_sign_negative`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
fn is_sign_negative(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns true for each element if it has a negative sign, including
`-0.0`, `NaN`s with negative sign bit and negative infinity.

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L77).
