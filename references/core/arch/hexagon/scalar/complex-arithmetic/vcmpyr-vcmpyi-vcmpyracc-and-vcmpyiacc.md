# Hexagon scalar: packed real or imaginary parts of complex products with `vcmpyr`, `vcmpyi`, `vcmpyracc` and `vcmpyiacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vcmpyr`

```rust
/// `Rdd32=vcmpyr(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vcmpyr_PP_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vcmpyr(Rss32,Rtt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vcmpyr_PP_s1_sat(rss: i64, rtt: i64) -> i64;
```

## `vcmpyi`

```rust
/// `Rdd32=vcmpyi(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vcmpyi_PP_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vcmpyi(Rss32,Rtt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vcmpyi_PP_s1_sat(rss: i64, rtt: i64) -> i64;
```

## `vcmpyracc`

```rust
/// `Rxx32+=vcmpyr(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vcmpyracc_PP_sat(rxx: i64, rss: i64, rtt: i64) -> i64;
```

## `vcmpyiacc`

```rust
/// `Rxx32+=vcmpyi(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vcmpyiacc_PP_sat(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L7914).
