# Hexagon scalar: starting DMA with `Q6_dmstart_A`, `Q6_dmlink_AA` and `Q6_dmresume_A`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `Q6_dmstart_A`

```rust
/// `dmstart(Rs32)`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
/// Requires: V68
pub unsafe fn Q6_dmstart_A(rs: i32);
```

## `Q6_dmlink_AA`

```rust
/// `dmlink(Rs32,Rt32)`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
/// Requires: V68
pub unsafe fn Q6_dmlink_AA(rs: i32, rt: i32);
```

## `Q6_dmresume_A`

```rust
/// `dmresume(Rs32)`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
/// Requires: V68
pub unsafe fn Q6_dmresume_A(rs: i32);
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L12167).
