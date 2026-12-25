# `SimdUint`: bits with `swap_bytes`, `reverse_bits`, `count_ones`, `leading_zeros`, `trailing_zeros` and the other counts

## `swap_bytes`

```rust
fn swap_bytes(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Reverses the byte order of each element.

## `reverse_bits`

```rust
fn reverse_bits(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Reverses the order of bits in each elemnent.
The least significant bit becomes the most significant bit, second least-significant bit becomes second most-significant bit, etc.

## `count_ones`

```rust
fn count_ones(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the number of ones in the binary representation of each element.

## `count_zeros`

```rust
fn count_zeros(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the number of zeros in the binary representation of each element.

## `leading_zeros`

```rust
fn leading_zeros(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the number of leading zeros in the binary representation of each element.

## `trailing_zeros`

```rust
fn trailing_zeros(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the number of trailing zeros in the binary representation of each element.

## `leading_ones`

```rust
fn leading_ones(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the number of leading ones in the binary representation of each element.

## `trailing_ones`

```rust
fn trailing_ones(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Returns the number of trailing ones in the binary representation of each element.

Source: [`uint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/uint.rs#L98).
