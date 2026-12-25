# Arm DSP `__smulwb` and `__smulwt`: 32-bit by 16-bit products

Arm DSP intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__smulwb`

```rust
/// Insert a SMULWB instruction
///
/// Multiplies the 32-bit signed first operand with the low halfword
/// (as a 16-bit signed integer) of the second operand.
/// Return the top 32 bits of the 48-bit product
pub unsafe fn __smulwb(a: i32, b: i32) -> i32;
```

## `__smulwt`

```rust
/// Insert a SMULWT instruction
///
/// Multiplies the 32-bit signed first operand with the high halfword
/// (as a 16-bit signed integer) of the second operand.
/// Return the top 32 bits of the 48-bit product
pub unsafe fn __smulwt(a: i32, b: i32) -> i32;
```

Source: [`dsp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/dsp.rs#L122).
