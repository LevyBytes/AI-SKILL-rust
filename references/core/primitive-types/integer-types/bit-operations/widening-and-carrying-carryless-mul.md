# Unsigned integer types: full-width carry-less products with `widening_carryless_mul` and `carrying_carryless_mul`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `widening_carryless_mul`

For `u8`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_carryless_mul(self, rhs: u8) -> u16
```

For `u16`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_carryless_mul(self, rhs: u16) -> u32
```

For `u32`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_carryless_mul(self, rhs: u32) -> u64
```

For `u64`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_carryless_mul(self, rhs: u64) -> u128
```

For `u8`, `u16`, `u32` and `u64`:

`impl u64`. Nightly-only: `uint_carryless_mul`; const is nightly-only: `uint_carryless_mul`.

Performs a widening carry-less multiplication.

### Examples

For `u64`:

```rust
#![feature(uint_carryless_mul)]

assert_eq!(u64::MAX.widening_carryless_mul(u64::MAX), u128::MAX / 3);
```

## `carrying_carryless_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn carrying_carryless_mul(self, rhs: Self, carry: Self) -> (Self, Self)
```

`impl u64`. Nightly-only: `uint_carryless_mul`; const is nightly-only: `uint_carryless_mul`.

Calculates the "full carryless multiplication" without the possibility to overflow.

This returns the low-order (wrapping) bits and the high-order (overflow) bits
of the result as two separate values, in that order.

### Examples

Please note that this example is shared among integer types, which is why `u8` is used.

```rust
#![feature(uint_carryless_mul)]

assert_eq!(0b1000_0000u8.carrying_carryless_mul(0b1000_0000, 0b0000), (0, 0b0100_0000));
assert_eq!(0b1000_0000u8.carrying_carryless_mul(0b1000_0000, 0b1111), (0b1111, 0b0100_0000));
assert_eq!(u64::MAX.carrying_carryless_mul(u64::MAX, u64::MAX), (!(u64::MAX / 3), u64::MAX / 3));
```

Examples for [`u8`, `u16` and `u32`](widening-and-carrying-carryless-mul-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L617).
