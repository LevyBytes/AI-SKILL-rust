# Hexagon scalar: reducing minimum with `vrminh`, `vrminuh`, `vrminw` and `vrminuw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vrminh`

```rust
/// `Rxx32=vrminh(Rss32,Ru32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrminh_PR(rxx: i64, rss: i64, ru: i32) -> i64;
```

## `vrminuh`

```rust
/// `Rxx32=vrminuh(Rss32,Ru32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrminuh_PR(rxx: i64, rss: i64, ru: i32) -> i64;
```

## `vrminw`

```rust
/// `Rxx32=vrminw(Rss32,Ru32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrminw_PR(rxx: i64, rss: i64, ru: i32) -> i64;
```

## `vrminuw`

```rust
/// `Rxx32=vrminuw(Rss32,Ru32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrminuw_PR(rxx: i64, rss: i64, ru: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4151).
