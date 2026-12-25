# SSE4.1: non-temporal load with `_mm_stream_load_si128`

SSE4.1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `stream_load_si128`

```rust
/// Load 128-bits of integer data from memory into dst. mem_addr must be aligned on a 16-byte
/// boundary or a general-protection exception may be generated. To minimize caching, the data
/// is flagged as non-temporal (unlikely to be used again soon)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_stream_load_si128)
// Stable since 1.82.0
#[target_feature(enable = "sse4.1")]
pub unsafe fn _mm_stream_load_si128(mem_addr: *const __m128i) -> __m128i;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse41.rs#L1154).
