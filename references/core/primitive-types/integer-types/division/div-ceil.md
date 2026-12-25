# Integer types: `div_ceil`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `div_ceil`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_ceil(self, rhs: Self) -> Self
```

For the signed types:

`impl i64`. Nightly-only: `int_roundings`.

For the unsigned types:

`impl u64`. Stable since 1.73.0; const since 1.73.0.

For all these types:

Calculates the quotient of `self` and `rhs`, rounding the result towards positive infinity.

### Panics

For the signed types:

This function will panic if `rhs` is zero or if `self` is [`Self::MIN`](../min.md#min)
and `rhs` is -1. This behavior is not affected by the `overflow-checks` flag.

For the unsigned types:

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
#![feature(int_roundings)]
let a: i64 = 8;
let b = 3;

assert_eq!(a.div_ceil(b), 3);
assert_eq!(a.div_ceil(-b), -2);
assert_eq!((-a).div_ceil(b), -2);
assert_eq!((-a).div_ceil(-b), 3);
```

For the unsigned types:

```rust
assert_eq!(7_u64.div_ceil(4), 2);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
