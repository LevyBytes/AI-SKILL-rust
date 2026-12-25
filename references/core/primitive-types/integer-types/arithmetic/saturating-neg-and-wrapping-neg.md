# Integer types: negation that clamps or wraps with `saturating_neg` and `wrapping_neg`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `saturating_neg`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_neg(self) -> Self
```

`impl i64`. Stable since 1.45.0; const since 1.47.0.

Saturating integer negation. Computes `-self`, returning `MAX` if `self == MIN`
instead of overflowing.

### Examples

For the signed types:

```rust
assert_eq!(100i64.saturating_neg(), -100);
assert_eq!((-100i64).saturating_neg(), 100);
assert_eq!(i64::MIN.saturating_neg(), i64::MAX);
assert_eq!(i64::MAX.saturating_neg(), i64::MIN + 1);
```

## `wrapping_neg`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_neg(self) -> Self
```

`impl i64`. Stable since 1.2.0; const since 1.32.0.

For the signed types:

Wrapping (modular) negation. Computes `-self`, wrapping around at the boundary
of the type.

For the unsigned types:

Wrapping (modular) negation. Computes `-self`,
wrapping around at the boundary of the type.

For the signed types:

The only case where such wrapping can occur is when one negates [`MIN`](../min.md#min) on a signed type (where [`MIN`](../min.md#min)
is the negative minimal value for the type); this is a positive value that is too large to represent
in the type. In such a case, this function returns [`MIN`](../min.md#min) itself.

For the unsigned types:

Since unsigned types do not have negative equivalents
all applications of this function will wrap (except for `-0`).
For values smaller than the corresponding signed type's maximum
the result is the same as casting the corresponding signed value.
Any larger values are equivalent to `MAX + 1 - (val - MAX - 1)` where
`MAX` is the corresponding signed type's maximum.

### Examples

For the signed types:

```rust
assert_eq!(100i64.wrapping_neg(), -100);
assert_eq!((-100i64).wrapping_neg(), 100);
assert_eq!(i64::MIN.wrapping_neg(), i64::MIN);
```

For the unsigned types:

```rust
assert_eq!(0_u64.wrapping_neg(), 0);
assert_eq!(u64::MAX.wrapping_neg(), 1);
assert_eq!(13_u64.wrapping_neg(), (!13) + 1);
assert_eq!(42_u64.wrapping_neg(), !(42 - 1));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
