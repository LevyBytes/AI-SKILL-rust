# Integer types: logarithm in base 2 with `ilog2` and `checked_ilog2`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `ilog2`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn ilog2(self) -> u32
```

`impl i64`. Stable since 1.67.0; const since 1.67.0.

Returns the base 2 logarithm of the number, rounded down.

### Panics

For the signed types:

This function will panic if `self` is less than or equal to zero.

For the unsigned types:

This function will panic if `self` is zero.

### Examples

```rust
assert_eq!(2i64.ilog2(), 1);
```

## `checked_ilog2`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_ilog2(self) -> Option<u32>
```

`impl i64`. Stable since 1.67.0; const since 1.67.0.

Returns the base 2 logarithm of the number, rounded down.

For the signed types:

Returns `None` if the number is negative or zero.

For the unsigned types:

Returns `None` if the number is zero.

For the signed types:

Note that for non-negative numbers, this is equivalent to
[`highest_one`](../bit-operations/highest-one-and-lowest-one.md#highest_one).

For the unsigned types:

Note that this is equivalent to [`highest_one`](../bit-operations/highest-one-and-lowest-one.md#highest_one).

### Examples

```rust
assert_eq!(2i64.checked_ilog2(), Some(1));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
