# MOVRS: read-shared loads `_movrs_i8`, `_movrs_i16`, `_movrs_i32` and `_movrs_i64`

MOVRS intrinsics, `std::arch::x86_64`. Nightly-only: `movrs_target_feature`.

## `movrs_i8`

```rust
/// Moves a byte from the source to the destination, with an indication that the source memory
/// location is likely to become read-shared by multiple processors, i.e., read in the future by at
/// least one other processor before it is written, assuming it is ever written in the future.
#[target_feature(enable = "movrs")]
pub unsafe fn _movrs_i8(src: *const i8) -> i8;
```

## `movrs_i16`

```rust
/// Moves a 16-bit word from the source to the destination, with an indication that the source memory
/// location is likely to become read-shared by multiple processors, i.e., read in the future by at
/// least one other processor before it is written, assuming it is ever written in the future.
#[target_feature(enable = "movrs")]
pub unsafe fn _movrs_i16(src: *const i16) -> i16;
```

## `movrs_i32`

```rust
/// Moves a 32-bit doubleword from the source to the destination, with an indication that the source
/// memory location is likely to become read-shared by multiple processors, i.e., read in the future
/// by at least one other processor before it is written, assuming it is ever written in the future.
#[target_feature(enable = "movrs")]
pub unsafe fn _movrs_i32(src: *const i32) -> i32;
```

## `movrs_i64`

```rust
/// Moves a 64-bit quadword from the source to the destination, with an indication that the source
/// memory location is likely to become read-shared by multiple processors, i.e., read in the future
/// by at least one other processor before it is written, assuming it is ever written in the future.
#[target_feature(enable = "movrs")]
pub unsafe fn _movrs_i64(src: *const i64) -> i64;
```

Source: [`movrs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/movrs.rs#L24).
