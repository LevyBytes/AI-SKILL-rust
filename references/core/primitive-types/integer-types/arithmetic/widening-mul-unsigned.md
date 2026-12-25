# Integer types: `widening_mul`, unsigned types

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `widening_mul`

For `u8`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_mul(self, rhs: Self) -> u16
```

For `u16`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_mul(self, rhs: Self) -> u32
```

For `u32`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_mul(self, rhs: Self) -> u64
```

For `u64`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_mul(self, rhs: Self) -> u128
```

For `u8`, `u16`, `u32` and `u64`:

`impl u64`. Nightly-only: `widening_mul`; const is nightly-only: `widening_mul`.

Widening multiplication. Computes `self * rhs`, widening to a larger integer.

The returned value is always exact and can never overflow.

Note that this method is semantically equivalent to [`carrying_mul`](carrying-mul-u64.md#carrying_mul) with a
carry of zero, with the latter instead returning a tuple denoting the low and
high parts of the result. Consider using it instead if you need
interoperability with other big int helper functions, or if this method isn't
available for a given type.

### Examples

For `u64`:

```rust
#![feature(widening_mul)]

assert_eq!(u64::MAX.widening_mul(0_u64), 0);
assert_eq!(u64::MAX.widening_mul(u64::MAX), u64::MAX as u128 * u64::MAX as u128);
```

Examples for [`u8`, `u16` and `u32`](widening-mul-unsigned-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
