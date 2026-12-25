# AVX-512BW: `_kand_mask32`, `_kandn_mask32`, `_knot_mask32`, `_kor_mask32`, `_kxnor_mask32` and `_kxor_mask32`, bitwise logic

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `kand_mask32`

```rust
/// Compute the bitwise AND of 32-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kand_mask32&expand=3213)
#[target_feature(enable = "avx512bw")]
pub fn _kand_mask32(a: __mmask32, b: __mmask32) -> __mmask32;
```

## `kandn_mask32`

```rust
/// Compute the bitwise NOT of 32-bit masks a and then AND with b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kandn_mask32&expand=3219)
#[target_feature(enable = "avx512bw")]
pub fn _kandn_mask32(a: __mmask32, b: __mmask32) -> __mmask32;
```

## `knot_mask32`

```rust
/// Compute the bitwise NOT of 32-bit mask a, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_knot_mask32&expand=3234)
#[target_feature(enable = "avx512bw")]
pub fn _knot_mask32(a: __mmask32) -> __mmask32;
```

## `kor_mask32`

```rust
/// Compute the bitwise OR of 32-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kor_mask32&expand=3240)
#[target_feature(enable = "avx512bw")]
pub fn _kor_mask32(a: __mmask32, b: __mmask32) -> __mmask32;
```

## `kxnor_mask32`

```rust
/// Compute the bitwise XNOR of 32-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kxnor_mask32&expand=3286)
#[target_feature(enable = "avx512bw")]
pub fn _kxnor_mask32(a: __mmask32, b: __mmask32) -> __mmask32;
```

## `kxor_mask32`

```rust
/// Compute the bitwise XOR of 32-bit masks a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kxor_mask32&expand=3292)
#[target_feature(enable = "avx512bw")]
pub fn _kxor_mask32(a: __mmask32, b: __mmask32) -> __mmask32;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L10989).
