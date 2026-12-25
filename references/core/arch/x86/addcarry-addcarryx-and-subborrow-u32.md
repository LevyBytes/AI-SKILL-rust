# ADX: add with carry and subtract with borrow, `_addcarry_u32`, `_addcarryx_u32` and `_subborrow_u32`

ADX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.33.0.

## `addcarry_u32`

```rust
/// Adds unsigned 32-bit integers `a` and `b` with unsigned 8-bit carry-in `c_in`
/// (carry or overflow flag), and store the unsigned 32-bit result in `out`, and the carry-out
/// is returned (carry or overflow flag).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_addcarry_u32)
pub fn _addcarry_u32(c_in: u8, a: u32, b: u32, out: &mut u32) -> u8;
```

## `addcarryx_u32`

```rust
/// Adds unsigned 32-bit integers `a` and `b` with unsigned 8-bit carry-in `c_in`
/// (carry or overflow flag), and store the unsigned 32-bit result in `out`, and
/// the carry-out is returned (carry or overflow flag).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_addcarryx_u32)
#[target_feature(enable = "adx")]
pub fn _addcarryx_u32(c_in: u8, a: u32, b: u32, out: &mut u32) -> u8;
```

## `subborrow_u32`

```rust
/// Adds unsigned 32-bit integers `a` and `b` with unsigned 8-bit carry-in `c_in`
/// (carry or overflow flag), and store the unsigned 32-bit result in `out`, and
/// the carry-out is returned (carry or overflow flag).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_subborrow_u32)
pub fn _subborrow_u32(c_in: u8, a: u32, b: u32, out: &mut u32) -> u8;
```

Source: [`adx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/adx.rs#L20).
