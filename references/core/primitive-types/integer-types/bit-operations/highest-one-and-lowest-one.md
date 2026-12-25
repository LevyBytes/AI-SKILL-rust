# Integer types: index of the outermost set bits with `highest_one` and `lowest_one`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `highest_one`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn highest_one(self) -> Option<u32>
```

`impl i64`. Stable since 1.97.0; const since 1.97.0.

Returns the index of the highest bit set to one in `self`, or `None`
if `self` is `0`.

For the signed types:

Note that for non-negative numbers, this is equivalent to
[`checked_ilog2`](../powers-roots-and-logarithms/ilog2-and-checked-ilog2.md#checked_ilog2).

For the unsigned types:

Note that this is equivalent to [`checked_ilog2`](../powers-roots-and-logarithms/ilog2-and-checked-ilog2.md#checked_ilog2).

### Examples

```rust
assert_eq!(0b0_i64.highest_one(), None);
assert_eq!(0b1_i64.highest_one(), Some(0));
assert_eq!(0b1_0000_i64.highest_one(), Some(4));
assert_eq!(0b1_1111_i64.highest_one(), Some(4));
```

## `lowest_one`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn lowest_one(self) -> Option<u32>
```

`impl i64`. Stable since 1.97.0; const since 1.97.0.

Returns the index of the lowest bit set to one in `self`, or `None`
if `self` is `0`.

### Examples

```rust
assert_eq!(0b0_i64.lowest_one(), None);
assert_eq!(0b1_i64.lowest_one(), Some(0));
assert_eq!(0b1_0000_i64.lowest_one(), Some(4));
assert_eq!(0b1_1111_i64.lowest_one(), Some(0));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
