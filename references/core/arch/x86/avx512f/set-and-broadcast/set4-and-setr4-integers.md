# AVX-512F: repeating four listed integers with `set4_epi32`, `setr4_epi32`, `set4_epi64` and `setr4_epi64`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `set4_epi32`

```rust
/// Set packed 32-bit integers in dst with the repeated 4 element sequence.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_set4_epi32&expand=4982)
#[target_feature(enable = "avx512f")]
pub fn _mm512_set4_epi32(d: i32, c: i32, b: i32, a: i32) -> __m512i;
```

## `setr4_epi32`

```rust
/// Set packed 32-bit integers in dst with the repeated 4 element sequence in reverse order.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_setr4_epi32&expand=5009)
#[target_feature(enable = "avx512f")]
pub fn _mm512_setr4_epi32(d: i32, c: i32, b: i32, a: i32) -> __m512i;
```

## `set4_epi64`

```rust
/// Set packed 64-bit integers in dst with the repeated 4 element sequence.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_set4_epi64&expand=4983)
#[target_feature(enable = "avx512f")]
pub fn _mm512_set4_epi64(d: i64, c: i64, b: i64, a: i64) -> __m512i;
```

## `setr4_epi64`

```rust
/// Set packed 64-bit integers in dst with the repeated 4 element sequence in reverse order.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_setr4_epi64&expand=5010)
#[target_feature(enable = "avx512f")]
pub fn _mm512_setr4_epi64(d: i64, c: i64, b: i64, a: i64) -> __m512i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L16993).
