# `SimdFloat`: `to_bits` and `from_bits` with the `Bits` type

## `to_bits`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn to_bits(self) -> Self::Bits
```

Required. Nightly-only: `portable_simd`.

Raw transmutation to an unsigned integer vector type with the
same size and number of elements.

## `from_bits`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn from_bits(bits: Self::Bits) -> Self
```

Required. Nightly-only: `portable_simd`.

Raw transmutation from an unsigned integer vector type with the
same size and number of elements.

## `Bits`

```rust
type Bits
```

Required. Nightly-only: `portable_simd`.

Bit representation of this SIMD vector type.

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L67).
