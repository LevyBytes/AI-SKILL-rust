# ADX: add with carry and subtract with borrow, `_addcarry_u64`, `_addcarryx_u64` and `_subborrow_u64`

ADX intrinsics, `std::arch::x86_64`. Stable since 1.33.0.

## `addcarry_u64`

```rust
/// Adds unsigned 64-bit integers `a` and `b` with unsigned 8-bit carry-in `c_in`
/// (carry or overflow flag), and store the unsigned 64-bit result in `out`, and the carry-out
/// is returned (carry or overflow flag).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_addcarry_u64)
pub fn _addcarry_u64(c_in: u8, a: u64, b: u64, out: &mut u64) -> u8;
```

## `addcarryx_u64`

```rust
/// Adds unsigned 64-bit integers `a` and `b` with unsigned 8-bit carry-in `c_in`
/// (carry or overflow flag), and store the unsigned 64-bit result in `out`, and
/// the carry-out is returned (carry or overflow flag).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_addcarryx_u64)
#[target_feature(enable = "adx")]
pub fn _addcarryx_u64(c_in: u8, a: u64, b: u64, out: &mut u64) -> u8;
```

## `subborrow_u64`

```rust
/// Adds unsigned 64-bit integers `a` and `b` with unsigned 8-bit carry-in `c_in`.
/// (carry or overflow flag), and store the unsigned 64-bit result in `out`, and
/// the carry-out is returned (carry or overflow flag).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_subborrow_u64)
pub fn _subborrow_u64(c_in: u8, a: u64, b: u64, out: &mut u64) -> u8;
```

Source: [`adx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/adx.rs#L20).
