# Integer types: `wrapping_rem_euclid`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `wrapping_rem_euclid`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_rem_euclid(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.38.0; const since 1.52.0.

For the signed types:

Wrapping Euclidean remainder. Computes `self.rem_euclid(rhs)`, wrapping around
at the boundary of the type.

For the unsigned types:

Wrapping Euclidean modulo. Computes `self.rem_euclid(rhs)`.

For the signed types:

Wrapping will only occur in `MIN % -1` on a signed type (where [`MIN`](../min.md#min) is
the negative minimal value for the type). In this case, this method returns 0.

For the unsigned types:

Wrapped modulo calculation on unsigned types is just the regular
remainder calculation. There's no way wrapping could ever happen.
This function exists so that all operations are accounted for in the
wrapping operations. Since, for the positive integers, all common
definitions of division are equal, this is exactly equal to
`self.wrapping_rem(rhs)`.

### Panics

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
assert_eq!(100i64.wrapping_rem_euclid(10), 0);
assert_eq!((-128i8).wrapping_rem_euclid(-1), 0);
```

For the unsigned types:

```rust
assert_eq!(100u64.wrapping_rem_euclid(10), 0);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
