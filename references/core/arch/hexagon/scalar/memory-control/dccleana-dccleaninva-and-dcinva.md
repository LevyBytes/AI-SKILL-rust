# Hexagon scalar: cleaning and invalidating the data cache with `Q6_dccleana_A`, `Q6_dccleaninva_A` and `Q6_dcinva_A`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `Q6_dccleana_A`

```rust
/// `dccleana(Rs32)`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
pub unsafe fn Q6_dccleana_A(rs: i32);
```

## `Q6_dccleaninva_A`

```rust
/// `dccleaninva(Rs32)`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
pub unsafe fn Q6_dccleaninva_A(rs: i32);
```

## `Q6_dcinva_A`

```rust
/// `dcinva(Rs32)`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
pub unsafe fn Q6_dcinva_A(rs: i32);
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11354).
