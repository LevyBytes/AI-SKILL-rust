# AVX-512F: OR, XOR and XNOR of masks with `_kor_mask16`, `_kxor_mask16` and `_kxnor_mask16`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `kor_mask16`

```rust
/// Compute the bitwise OR of 16-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=kor_mask16&expand=3239)
#[target_feature(enable = "avx512f")]
pub fn _kor_mask16(a: __mmask16, b: __mmask16) -> __mmask16;
```

## `kor`

```rust
/// Compute the bitwise OR of 16-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_kor&expand=3237)
#[target_feature(enable = "avx512f")]
pub fn _mm512_kor(a: __mmask16, b: __mmask16) -> __mmask16;
```

## `kxor_mask16`

```rust
/// Compute the bitwise XOR of 16-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=kxor_mask16&expand=3291)
#[target_feature(enable = "avx512f")]
pub fn _kxor_mask16(a: __mmask16, b: __mmask16) -> __mmask16;
```

## `kxor`

```rust
/// Compute the bitwise XOR of 16-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_kxor&expand=3289)
#[target_feature(enable = "avx512f")]
pub fn _mm512_kxor(a: __mmask16, b: __mmask16) -> __mmask16;
```

## `kxnor_mask16`

```rust
/// Compute the bitwise XNOR of 16-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=kxnor_mask16&expand=3285)
#[target_feature(enable = "avx512f")]
pub fn _kxnor_mask16(a: __mmask16, b: __mmask16) -> __mmask16;
```

## `kxnor`

```rust
/// Compute the bitwise XNOR of 16-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_kxnor&expand=3283)
#[target_feature(enable = "avx512f")]
pub fn _mm512_kxnor(a: __mmask16, b: __mmask16) -> __mmask16;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L30353).
