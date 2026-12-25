# SSE3: unaligned integer load with `_mm_lddqu_si128`

SSE3 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `lddqu_si128`

```rust
/// Loads 128-bits of integer data from unaligned memory.
/// This intrinsic may perform better than `_mm_loadu_si128`
/// when the data crosses a cache line boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_lddqu_si128)
// Stable since 1.27.0
#[target_feature(enable = "sse3")]
pub unsafe fn _mm_lddqu_si128(mem_addr: *const __m128i) -> __m128i;
```

Source: [`sse3.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse3.rs#L124).
