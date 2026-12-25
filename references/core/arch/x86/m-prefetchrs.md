# MOVRS: prefetching read-shared data with `_m_prefetchrs`

MOVRS intrinsics, `std::arch::x86` and `x86_64`. Nightly-only: `movrs_target_feature`.

## `m_prefetchrs`

```rust
/// Prefetches the cache line that contains address `p`, with an indication that the source memory
/// location is likely to become read-shared by multiple processors, i.e., read in the future by at
/// least one other processor before it is written, assuming it is ever written in the future.
///
/// Note: this intrinsic is safe to use even though it takes a raw pointer argument. In general, this
/// cannot change the behavior of the program, including not trapping on invalid pointers.
#[target_feature(enable = "movrs")]
pub fn _m_prefetchrs(p: *const u8);
```

Source: [`movrs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/movrs.rs#L21).
