# Integer types: `wrapping_div_euclid`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `wrapping_div_euclid`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_div_euclid(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.38.0; const since 1.52.0.

For the signed types:

Wrapping Euclidean division. Computes `self.div_euclid(rhs)`,
wrapping around at the boundary of the type.

For the unsigned types:

Wrapping Euclidean division. Computes `self.div_euclid(rhs)`.

For the signed types:

Wrapping will only occur in `MIN / -1` on a signed type (where [`MIN`](../min.md#min) is the negative minimal value
for the type). This is equivalent to `-MIN`, a positive value that is too large to represent in the
type. In this case, this method returns [`MIN`](../min.md#min) itself.

For the unsigned types:

Wrapped division on unsigned types is just normal division. There's
no way wrapping could ever happen. This function exists so that all
operations are accounted for in the wrapping operations. Since, for
the positive integers, all common definitions of division are equal,
this is exactly equal to `self.wrapping_div(rhs)`.

### Panics

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
assert_eq!(100i64.wrapping_div_euclid(10), 10);
assert_eq!((-128i8).wrapping_div_euclid(-1), -128);
```

For the unsigned types:

```rust
assert_eq!(100u64.wrapping_div_euclid(10), 10);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
