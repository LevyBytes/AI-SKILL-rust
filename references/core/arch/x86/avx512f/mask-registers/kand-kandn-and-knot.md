# AVX-512F: AND, inverted AND and NOT of masks with `_kand_mask16`, `_kandn_mask16` and `_knot_mask16`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `kand_mask16`

```rust
/// Compute the bitwise AND of 16-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=kand_mask16&expand=3212)
#[target_feature(enable = "avx512f")]
pub fn _kand_mask16(a: __mmask16, b: __mmask16) -> __mmask16;
```

## `kand`

```rust
/// Compute the bitwise AND of 16-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_kand&expand=3210)
#[target_feature(enable = "avx512f")]
pub fn _mm512_kand(a: __mmask16, b: __mmask16) -> __mmask16;
```

## `kandn_mask16`

```rust
/// Compute the bitwise NOT of 16-bit masks a and then AND with b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=kandn_mask16&expand=3218)
#[target_feature(enable = "avx512f")]
pub fn _kandn_mask16(a: __mmask16, b: __mmask16) -> __mmask16;
```

## `kandn`

```rust
/// Compute the bitwise NOT of 16-bit masks a and then AND with b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_kandn&expand=3216)
#[target_feature(enable = "avx512f")]
pub fn _mm512_kandn(a: __mmask16, b: __mmask16) -> __mmask16;
```

## `knot_mask16`

```rust
/// Compute the bitwise NOT of 16-bit mask a, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=knot_mask16&expand=3233)
#[target_feature(enable = "avx512f")]
pub fn _knot_mask16(a: __mmask16) -> __mmask16;
```

## `knot`

```rust
/// Compute the bitwise NOT of 16-bit mask a, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_knot&expand=3231)
#[target_feature(enable = "avx512f")]
pub fn _mm512_knot(a: __mmask16) -> __mmask16;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L30329).
