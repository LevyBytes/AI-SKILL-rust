# CLFLUSHOPT: flushing cache lines with `_mm_clflushopt`

CLFLUSHOPT intrinsics, `std::arch::x86` and `x86_64`. Nightly-only: `simd_x86_clflushopt`.

## `clflushopt`

```rust
/// Invalidates from every level of the cache hierarchy the cache line that
/// contains `p`.
///
/// Unlike [`_mm_clflush`], `CLFLUSHOPT` is only ordered with respect to older
/// writes to the flushed cache line and with respect to fence/locked
/// operations; it is *not* serialized against other `CLFLUSHOPT`/`CLFLUSH`
/// instructions or unrelated stores. This makes flushing a range of lines
/// substantially faster, but a fence (e.g. [`_mm_sfence`] or [`_mm_mfence`]) is
/// required afterward to order the flushes against subsequent operations.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_clflushopt)
///
/// # Safety
///
/// Unlike the prefetch intrinsics, `CLFLUSHOPT` is subject to all the
/// permission checking and faults associated with a byte load, so `p` must
/// point to a byte that is valid for reads.
///
/// [`_mm_clflush`]: crate::arch::x86::_mm_clflush
/// [`_mm_sfence`]: crate::arch::x86::_mm_sfence
/// [`_mm_mfence`]: crate::arch::x86::_mm_mfence
#[target_feature(enable = "clflushopt")]
pub unsafe fn _mm_clflushopt(p: *const u8);
```

Source: [`clflushopt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/clflushopt.rs#L37).
