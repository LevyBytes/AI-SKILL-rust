# AVX-512F: reading the lowest lane as a Rust scalar with `cvtsi512_si32`, `cvtss_f32` and `cvtsd_f64`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtsi512_si32`

```rust
/// Copy the lower 32-bit integer in a to dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_cvtsi512_si32&expand=1882)
#[target_feature(enable = "avx512f")]
pub fn _mm512_cvtsi512_si32(a: __m512i) -> i32;
```

## `cvtss_f32`

```rust
/// Copy the lower single-precision (32-bit) floating-point element of a to dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_cvtss_f32)
#[target_feature(enable = "avx512f")]
pub fn _mm512_cvtss_f32(a: __m512) -> f32;
```

## `cvtsd_f64`

```rust
/// Copy the lower double-precision (64-bit) floating-point element of a to dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_cvtsd_f64)
#[target_feature(enable = "avx512f")]
pub fn _mm512_cvtsd_f64(a: __m512d) -> f64;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L28035).
