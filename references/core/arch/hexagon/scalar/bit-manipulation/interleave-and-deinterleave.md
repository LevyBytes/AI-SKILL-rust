# Hexagon scalar: interleaving bits with `interleave` and `deinterleave`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `interleave`

```rust
/// `Rdd32=interleave(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_interleave_P(rss: i64) -> i64;
```

## `deinterleave`

```rust
/// `Rdd32=deinterleave(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_deinterleave_P(rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9895).
