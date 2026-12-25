# SSE2: flushing a cache line with `_mm_clflush`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `clflush`

```rust
/// Invalidates and flushes the cache line that contains `p` from all levels of
/// the cache hierarchy.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_clflush)
///
/// # Safety
///
/// Unlike the prefetch intrinsics, `CLFLUSH` is subject to all the permission
/// checking and faults associated with a byte load, so `p` must point to a
/// byte that is valid for reads.
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_clflush(p: *const u8);
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L42).
