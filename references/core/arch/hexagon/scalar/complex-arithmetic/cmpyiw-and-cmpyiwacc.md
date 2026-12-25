# Hexagon scalar: imaginary part of a complex product of words with `cmpyiw` and `cmpyiwacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cmpyiw`

```rust
/// `Rdd32=cmpyiw(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_P_cmpyiw_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=cmpyiw(Rss32,Rtt32*)`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_P_cmpyiw_PP_conj(rss: i64, rtt: i64) -> i64;

/// `Rd32=cmpyiw(Rss32,Rtt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_R_cmpyiw_PP_s1_sat(rss: i64, rtt: i64) -> i32;

/// `Rd32=cmpyiw(Rss32,Rtt32):<<1:rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_R_cmpyiw_PP_s1_rnd_sat(rss: i64, rtt: i64) -> i32;

/// `Rd32=cmpyiw(Rss32,Rtt32*):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_R_cmpyiw_PP_conj_s1_sat(rss: i64, rtt: i64) -> i32;
```

```rust
/// `Rd32=cmpyiw(Rss32,Rtt32*):<<1:rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_R_cmpyiw_PP_conj_s1_rnd_sat(rss: i64, rtt: i64) -> i32;
```

## `cmpyiwacc`

```rust
/// `Rxx32+=cmpyiw(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_P_cmpyiwacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=cmpyiw(Rss32,Rtt32*)`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_P_cmpyiwacc_PP_conj(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11881).
