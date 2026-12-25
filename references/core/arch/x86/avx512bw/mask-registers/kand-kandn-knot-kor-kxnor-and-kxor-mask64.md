# AVX-512BW: `_kand_mask64`, `_kandn_mask64`, `_knot_mask64`, `_kor_mask64`, `_kxnor_mask64` and `_kxor_mask64`, bitwise logic

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `kand_mask64`

```rust
/// Compute the bitwise AND of 64-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kand_mask64&expand=3214)
#[target_feature(enable = "avx512bw")]
pub fn _kand_mask64(a: __mmask64, b: __mmask64) -> __mmask64;
```

## `kandn_mask64`

```rust
/// Compute the bitwise NOT of 64-bit masks a and then AND with b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kandn_mask64&expand=3220)
#[target_feature(enable = "avx512bw")]
pub fn _kandn_mask64(a: __mmask64, b: __mmask64) -> __mmask64;
```

## `knot_mask64`

```rust
/// Compute the bitwise NOT of 64-bit mask a, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_knot_mask64&expand=3235)
#[target_feature(enable = "avx512bw")]
pub fn _knot_mask64(a: __mmask64) -> __mmask64;
```

## `kor_mask64`

```rust
/// Compute the bitwise OR of 64-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kor_mask64&expand=3241)
#[target_feature(enable = "avx512bw")]
pub fn _kor_mask64(a: __mmask64, b: __mmask64) -> __mmask64;
```

## `kxnor_mask64`

```rust
/// Compute the bitwise XNOR of 64-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kxnor_mask64&expand=3287)
#[target_feature(enable = "avx512bw")]
pub fn _kxnor_mask64(a: __mmask64, b: __mmask64) -> __mmask64;
```

## `kxor_mask64`

```rust
/// Compute the bitwise XOR of 64-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kxor_mask64&expand=3293)
#[target_feature(enable = "avx512bw")]
pub fn _kxor_mask64(a: __mmask64, b: __mmask64) -> __mmask64;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L11000).
