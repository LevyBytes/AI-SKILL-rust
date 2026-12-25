# Hexagon scalar: testing a TLB entry with `tlbmatch`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `tlbmatch`

```rust
/// `Pd4=tlbmatch(Rss32,Rt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_tlbmatch_PR(rss: i64, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3957).
