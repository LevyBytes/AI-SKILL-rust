# Integer types: `strict_div_euclid`, signed types

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `strict_div_euclid`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_div_euclid(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict Euclidean division. Computes `self.div_euclid(rhs)`, panicking
if overflow occurred.

### Panics

This function will panic if `rhs` is zero.

#### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

The only case where such an overflow can occur is when one divides `MIN / -1` on a signed type (where
[`MIN`](../min.md#min) is the negative minimal value for the type); the result of this is `-MIN`, a positive value
that is too large to represent in the type.

Note that this is equivalent to `div_euclid`: `MIN.div_euclid(-1)` will also panic both
in debug and release builds.

### Examples

For `i64` and `isize`:

```rust
assert_eq!((i64::MIN + 1).strict_div_euclid(-1), 9223372036854775807);
```

For all these types:

The following panics because of overflow:

```rust,should_panic
let _ = i64::MIN.strict_div_euclid(-1);
```

The following panics because of division by zero:

```rust,should_panic
let _ = (1i64).strict_div_euclid(0);
```

Examples for [`i8`, `i16`, `i32` and `i128`](strict-div-euclid-signed-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
