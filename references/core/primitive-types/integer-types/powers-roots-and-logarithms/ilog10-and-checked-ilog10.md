# Integer types: logarithm in base 10 with `ilog10` and `checked_ilog10`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `ilog10`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn ilog10(self) -> u32
```

`impl i64`. Stable since 1.67.0; const since 1.67.0.

Returns the base 10 logarithm of the number, rounded down.

### Panics

For the signed types:

This function will panic if `self` is less than or equal to zero.

For the unsigned types:

This function will panic if `self` is zero.

### Example

```rust
assert_eq!(10i64.ilog10(), 1);
```

## `checked_ilog10`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_ilog10(self) -> Option<u32>
```

`impl i64`. Stable since 1.67.0; const since 1.67.0.

Returns the base 10 logarithm of the number, rounded down.

For the signed types:

Returns `None` if the number is negative or zero.

For the unsigned types:

Returns `None` if the number is zero.

### Examples

For the unsigned types:

```rust
assert_eq!(10u64.checked_ilog10(), Some(1));
```

### Example

For the signed types:

```rust
assert_eq!(10i64.checked_ilog10(), Some(1));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
