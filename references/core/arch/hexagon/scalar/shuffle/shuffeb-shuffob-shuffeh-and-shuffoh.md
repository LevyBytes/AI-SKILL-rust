# Hexagon scalar: shuffling even or odd lanes with `shuffeb`, `shuffob`, `shuffeh` and `shuffoh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `shuffeb`

```rust
/// `Rdd32=shuffeb(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_shuffeb_PP(rss: i64, rtt: i64) -> i64;
```

## `shuffob`

```rust
/// `Rdd32=shuffob(Rtt32,Rss32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_shuffob_PP(rtt: i64, rss: i64) -> i64;
```

## `shuffeh`

```rust
/// `Rdd32=shuffeh(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_shuffeh_PP(rss: i64, rtt: i64) -> i64;
```

## `shuffoh`

```rust
/// `Rdd32=shuffoh(Rtt32,Rss32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_shuffoh_PP(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10431).
