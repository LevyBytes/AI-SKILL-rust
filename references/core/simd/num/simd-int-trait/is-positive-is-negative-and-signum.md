# `SimdInt`: `is_positive`, `is_negative` and `signum`

## `is_positive`

```rust
fn is_positive(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns true for each positive element and false if it is zero or negative.

## `is_negative`

```rust
fn is_negative(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns true for each negative element and false if it is zero or positive.

## `signum`

```rust
fn signum(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns numbers representing the sign of each element.

* `0` if the number is zero
* `1` if the number is positive
* `-1` if the number is negative

Source: [`int.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/int.rs#L130).
