# Bit test: `_bittest`, `_bittestandset`, `_bittestandreset` and `_bittestandcomplement`

Bit test intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.55.0.

## `bittest`

```rust
/// Returns the bit in position `b` of the memory addressed by `p`.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_bittest)
pub unsafe fn _bittest(p: *const i32, b: i32) -> u8;
```

## `bittestandset`

```rust
/// Returns the bit in position `b` of the memory addressed by `p`, then sets the bit to `1`.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_bittestandset)
pub unsafe fn _bittestandset(p: *mut i32, b: i32) -> u8;
```

## `bittestandreset`

```rust
/// Returns the bit in position `b` of the memory addressed by `p`, then resets that bit to `0`.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_bittestandreset)
pub unsafe fn _bittestandreset(p: *mut i32, b: i32) -> u8;
```

## `bittestandcomplement`

```rust
/// Returns the bit in position `b` of the memory addressed by `p`, then inverts that bit.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_bittestandcomplement)
pub unsafe fn _bittestandcomplement(p: *mut i32, b: i32) -> u8;
```

Source: [`bt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/bt.rs#L27).
