# Hexagon scalar: reducing products of words and even or odd halfwords with `vrmpyweh`, `vrmpywoh`, `vrmpywehacc` and `vrmpywohacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vrmpyweh`

```rust
/// `Rdd32=vrmpyweh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpyweh_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vrmpyweh(Rss32,Rtt32):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpyweh_PP_s1(rss: i64, rtt: i64) -> i64;
```

## `vrmpywoh`

```rust
/// `Rdd32=vrmpywoh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpywoh_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vrmpywoh(Rss32,Rtt32):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpywoh_PP_s1(rss: i64, rtt: i64) -> i64;
```

## `vrmpywehacc`

```rust
/// `Rxx32+=vrmpyweh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpywehacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vrmpyweh(Rss32,Rtt32):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpywehacc_PP_s1(rxx: i64, rss: i64, rtt: i64) -> i64;
```

## `vrmpywohacc`

```rust
/// `Rxx32+=vrmpywoh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpywohacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vrmpywoh(Rss32,Rtt32):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpywohacc_PP_s1(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8649).
