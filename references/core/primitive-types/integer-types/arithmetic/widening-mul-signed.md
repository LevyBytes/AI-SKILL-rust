# Integer types: `widening_mul`, signed types

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `widening_mul`

For `i8`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_mul(self, rhs: Self) -> i16
```

For `i16`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_mul(self, rhs: Self) -> i32
```

For `i32`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_mul(self, rhs: Self) -> i64
```

For `i64`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn widening_mul(self, rhs: Self) -> i128
```

For `i8`, `i16`, `i32` and `i64`:

`impl i64`. Nightly-only: `widening_mul`; const is nightly-only: `widening_mul`.

Widening multiplication. Computes `self * rhs`, widening to a larger integer.

The returned value is always exact and can never overflow.

Note that this method is semantically equivalent to [`carrying_mul`](carrying-mul-signed.md#carrying_mul) with a
carry of zero, with the latter instead returning a tuple denoting the low and
high parts of the result. Consider using it instead if you need
interoperability with other big int helper functions, or if this method isn't
available for a given type.

### Examples

For `i64`:

```rust
#![feature(widening_mul)]

assert_eq!(i64::MAX.widening_mul(0_i64), 0);
assert_eq!(i64::MAX.widening_mul(i64::MAX), i64::MAX as i128 * i64::MAX as i128);
```

Examples for [`i8`, `i16` and `i32`](widening-mul-signed-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L404).
