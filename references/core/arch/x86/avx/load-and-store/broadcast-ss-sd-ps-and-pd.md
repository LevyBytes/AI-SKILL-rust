# AVX: broadcasts from memory `_mm256_broadcast_ss`, `_mm256_broadcast_sd`, `_mm256_broadcast_ps` and `_mm256_broadcast_pd`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `broadcast_ss`

```rust
/// Broadcasts a single-precision (32-bit) floating-point element from memory
/// to all elements of the returned vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcast_ss)
#[target_feature(enable = "avx")]
pub fn _mm256_broadcast_ss(f: &f32) -> __m256;

/// Broadcasts a single-precision (32-bit) floating-point element from memory
/// to all elements of the returned vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcast_ss)
#[target_feature(enable = "avx")]
pub fn _mm_broadcast_ss(f: &f32) -> __m128;
```

## `broadcast_sd`

```rust
/// Broadcasts a double-precision (64-bit) floating-point element from memory
/// to all elements of the returned vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcast_sd)
#[target_feature(enable = "avx")]
pub fn _mm256_broadcast_sd(f: &f64) -> __m256d;
```

## `broadcast_ps`

```rust
/// Broadcasts 128 bits from memory (composed of 4 packed single-precision
/// (32-bit) floating-point elements) to all elements of the returned vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcast_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_broadcast_ps(a: &__m128) -> __m256;
```

## `broadcast_pd`

```rust
/// Broadcasts 128 bits from memory (composed of 2 packed double-precision
/// (64-bit) floating-point elements) to all elements of the returned vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcast_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_broadcast_pd(a: &__m128d) -> __m256d;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1367).
