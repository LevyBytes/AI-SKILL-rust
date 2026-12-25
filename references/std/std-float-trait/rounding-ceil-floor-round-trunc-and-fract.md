# `StdFloat`: `ceil`, `floor`, `round`, `round_ties_even`, `trunc` and `fract`

## `ceil`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn ceil(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Returns the smallest integer greater than or equal to each element.

## `floor`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn floor(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Returns the largest integer value less than or equal to each element.

## `round`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn round(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Rounds to the nearest integer value. Ties round toward zero.

## `trunc`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn trunc(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Returns the floating point's integer value, with its fractional part removed.

## `round_ties_even`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn round_ties_even(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Rounds each element to the nearest integer-valued float.
Ties are resolved by rounding to the number with an even least significant digit.

## `fract`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn fract(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the floating point's fractional value, with its integer part removed.

Source: [`std_float`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/std_float/src/lib.rs#L125).
