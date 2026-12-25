# `SimdInt`: `swap_bytes` and `reverse_bits`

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

Source: [`int.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/int.rs#L215).
