# Integer types: `rem_euclid`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `rem_euclid`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn rem_euclid(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.38.0; const since 1.52.0.

For the signed types:

Calculates the least nonnegative remainder of `self` when
divided by `rhs`.

For the unsigned types:

Calculates the least remainder of `self` when divided by
`rhs`.

For the signed types:

This is done as if by the Euclidean division algorithm -- given
`r = self.rem_euclid(rhs)`, the result satisfies
`self = rhs * self.div_euclid(rhs) + r` and `0 <= r < abs(rhs)`.

For the unsigned types:

Since, for the positive integers, all common
definitions of division are equal, this
is exactly equal to `self % rhs`.

### Panics

For the signed types:

[Panics for a zero `rhs` and for `MIN` divided by -1, whatever the overflow checks](div-ceil.md#panics).

For the unsigned types:

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
let a: i64 = 7; // or any other integer type
let b = 4;

assert_eq!(a.rem_euclid(b), 3);
assert_eq!((-a).rem_euclid(b), 1);
assert_eq!(a.rem_euclid(-b), 3);
assert_eq!((-a).rem_euclid(-b), 1);
```

This will panic:

```rust,should_panic
let _ = i64::MIN.rem_euclid(-1);
```

For the unsigned types:

```rust
assert_eq!(7u64.rem_euclid(4), 3); // or any other integer type
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
