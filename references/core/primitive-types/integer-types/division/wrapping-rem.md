# Integer types: `wrapping_rem`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `wrapping_rem`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_rem(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.2.0; const since 1.52.0.

For the signed types:

Wrapping (modular) remainder. Computes `self % rhs`, wrapping around at the
boundary of the type.

For the unsigned types:

Wrapping (modular) remainder. Computes `self % rhs`.

For the signed types:

Such wrap-around never actually occurs mathematically; implementation artifacts make `x % y`
invalid for `MIN / -1` on a signed type (where [`MIN`](../min.md#min) is the negative minimal value). In such a case,
this function returns `0`.

For the unsigned types:

Wrapped remainder calculation on unsigned types is just the regular
remainder calculation. There's no way wrapping could ever happen.
This function exists so that all operations are accounted for in the
wrapping operations.

### Panics

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
assert_eq!(100i64.wrapping_rem(10), 0);
assert_eq!((-128i8).wrapping_rem(-1), 0);
```

For the unsigned types:

```rust
assert_eq!(100u64.wrapping_rem(10), 0);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
