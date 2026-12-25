# `SimdInt`: `count_ones`, `count_zeros`, `leading_zeros`, `trailing_zeros`, `leading_ones` and `trailing_ones`

## `count_ones`

```rust
fn count_ones(self) -> Self::Unsigned
```

Required. Nightly-only: `portable_simd`.

Returns the number of ones in the binary representation of each element.

## `count_zeros`

```rust
fn count_zeros(self) -> Self::Unsigned
```

Required. Nightly-only: `portable_simd`.

Returns the number of zeros in the binary representation of each element.

## `leading_zeros`

```rust
fn leading_zeros(self) -> Self::Unsigned
```

Required. Nightly-only: `portable_simd`.

Returns the number of leading zeros in the binary representation of each element.

## `trailing_zeros`

```rust
fn trailing_zeros(self) -> Self::Unsigned
```

Required. Nightly-only: `portable_simd`.

Returns the number of trailing zeros in the binary representation of each element.

## `leading_ones`

```rust
fn leading_ones(self) -> Self::Unsigned
```

Required. Nightly-only: `portable_simd`.

Returns the number of leading ones in the binary representation of each element.

## `trailing_ones`

```rust
fn trailing_ones(self) -> Self::Unsigned
```

Required. Nightly-only: `portable_simd`.

Returns the number of trailing ones in the binary representation of each element.

Source: [`int.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/int.rs#L222).
