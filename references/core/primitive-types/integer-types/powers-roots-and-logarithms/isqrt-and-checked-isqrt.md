# Integer types: integer square root with `isqrt` and `checked_isqrt`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `isqrt`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn isqrt(self) -> Self
```

`impl i64`. Stable since 1.84.0; const since 1.84.0.

Returns the integer square root of the number, rounded down.

This function returns the **principal (non-negative) square root**.
For a given number `n`, although both `x` and `-x` satisfy x<sup>2</sup> = n,
this function always returns the non-negative value.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn isqrt(self) -> Self
```

`impl u64`. Stable since 1.84.0; const since 1.84.0.

Returns the square root of the number, rounded down.

### Panics

For the signed types:

This function will panic if `self` is negative.

### Examples

```rust
assert_eq!(10i64.isqrt(), 3);
```

## `checked_isqrt`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_isqrt(self) -> Option<Self>
```

`impl i64`. Stable since 1.84.0; const since 1.84.0.

Returns the integer square root of the number, rounded down.

This function returns the **principal (non-negative) square root**.
For a given number `n`, although both `x` and `-x` satisfy x<sup>2</sup> = n,
this function always returns the non-negative value.

Returns `None` if `self` is negative.

### Examples

For the signed types:

```rust
assert_eq!(10i64.checked_isqrt(), Some(3));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
