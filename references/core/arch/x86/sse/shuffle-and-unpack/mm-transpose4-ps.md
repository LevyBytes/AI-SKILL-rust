# SSE: transposing a 4x4 matrix with `_MM_TRANSPOSE4_PS`

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `MM_TRANSPOSE4_PS`

```rust
/// Transpose the 4x4 matrix formed by 4 rows of __m128 in place.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_MM_TRANSPOSE4_PS)
// Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse")]
pub fn _MM_TRANSPOSE4_PS(
    row0: &mut __m128,
    row1: &mut __m128,
    row2: &mut __m128,
    row3: &mut __m128,
);
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1972).
