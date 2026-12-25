# Bit test: `_bittest64`, `_bittestandset64`, `_bittestandreset64` and `_bittestandcomplement64`

Bit test intrinsics, `std::arch::x86_64`. Stable since 1.55.0.

## `bittest64`

```rust
/// Returns the bit in position `b` of the memory addressed by `p`.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_bittest64)
pub unsafe fn _bittest64(p: *const i64, b: i64) -> u8;
```

## `bittestandset64`

```rust
/// Returns the bit in position `b` of the memory addressed by `p`, then sets the bit to `1`.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_bittestandset64)
pub unsafe fn _bittestandset64(p: *mut i64, b: i64) -> u8;
```

## `bittestandreset64`

```rust
/// Returns the bit in position `b` of the memory addressed by `p`, then resets that bit to `0`.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_bittestandreset64)
pub unsafe fn _bittestandreset64(p: *mut i64, b: i64) -> u8;
```

## `bittestandcomplement64`

```rust
/// Returns the bit in position `b` of the memory addressed by `p`, then inverts that bit.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_bittestandcomplement64)
pub unsafe fn _bittestandcomplement64(p: *mut i64, b: i64) -> u8;
```

Source: [`bt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/bt.rs#L27).
