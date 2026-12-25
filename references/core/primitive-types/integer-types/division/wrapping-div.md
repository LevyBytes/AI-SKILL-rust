# Integer types: `wrapping_div`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `wrapping_div`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_div(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.2.0; const since 1.52.0.

For the signed types:

Wrapping (modular) division. Computes `self / rhs`, wrapping around at the
boundary of the type.

For the unsigned types:

Wrapping (modular) division. Computes `self / rhs`.

For the signed types:

The only case where such wrapping can occur is when one divides `MIN / -1` on a signed type (where
[`MIN`](../min.md#min) is the negative minimal value for the type); this is equivalent to `-MIN`, a positive value
that is too large to represent in the type. In such a case, this function returns [`MIN`](../min.md#min) itself.

For the unsigned types:

Wrapped division on unsigned types is just normal division. There's
no way wrapping could ever happen. This function exists so that all
operations are accounted for in the wrapping operations.

### Panics

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
assert_eq!(100i64.wrapping_div(10), 10);
assert_eq!((-128i8).wrapping_div(-1), -128);
```

For the unsigned types:

```rust
assert_eq!(100u64.wrapping_div(10), 10);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
