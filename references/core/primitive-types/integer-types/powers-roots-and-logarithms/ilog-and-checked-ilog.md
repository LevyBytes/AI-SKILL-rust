# Integer types: logarithm in any base with `ilog` and `checked_ilog`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `ilog`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn ilog(self, base: Self) -> u32
```

`impl i64`. Stable since 1.67.0; const since 1.67.0.

Returns the logarithm of the number with respect to an arbitrary base,
rounded down.

This method might not be optimized owing to implementation details;
[`ilog2`](ilog2-and-checked-ilog2.md#ilog2) can produce results more efficiently for base 2,
and [`ilog10`](ilog10-and-checked-ilog10.md#ilog10) can produce results more efficiently for base 10.

### Panics

For the signed types:

This function will panic if `self` is less than or equal to zero,
or if `base` is less than 2.

For the unsigned types:

This function will panic if `self` is zero, or if `base` is less than 2.

### Examples

```rust
assert_eq!(5i64.ilog(5), 1);
```

## `checked_ilog`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_ilog(self, base: Self) -> Option<u32>
```

`impl i64`. Stable since 1.67.0; const since 1.67.0.

Returns the logarithm of the number with respect to an arbitrary base,
rounded down.

For the signed types:

Returns `None` if the number is negative or zero, or if the base is not at least 2.

For the unsigned types:

Returns `None` if the number is zero, or if the base is not at least 2.

For all these types:

This method might not be optimized owing to implementation details;
`checked_ilog2` can produce results more efficiently for base 2, and
`checked_ilog10` can produce results more efficiently for base 10.

### Examples

For the signed types:

```rust
assert_eq!(5i64.checked_ilog(5), Some(1));
```

For the unsigned types:

```rust
assert_eq!(5u64.checked_ilog(5), Some(1));
assert_eq!(4u64.checked_ilog(5), Some(0));
assert_eq!(5u64.checked_ilog(0), None);
assert_eq!(5u64.checked_ilog(1), None);
assert_eq!(0u64.checked_ilog(1), None);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
