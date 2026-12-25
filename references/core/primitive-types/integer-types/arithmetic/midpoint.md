# Integer types: average of two values with `midpoint`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

For `i8`, `i16`, `i32`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn midpoint(self, rhs: u64) -> u64
```

For `i64`, `i128` and `isize`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn midpoint(self, rhs: Self) -> Self
```

For the signed types:

`impl i64`. Stable since 1.87.0; const since 1.87.0.

For the unsigned types:

`impl u64`. Stable since 1.85.0; const since 1.85.0.

For all these types:

Calculates the midpoint (average) between `self` and `rhs`.

For the signed types:

`midpoint(a, b)` is `(a + b) / 2` as if it were performed in a
sufficiently-large signed integral type. This implies that the result is
always rounded towards zero and that no overflow will ever occur.

For the unsigned types:

`midpoint(a, b)` is `(a + b) / 2` as if it were performed in a
sufficiently-large unsigned integral type. This implies that the result is
always rounded towards zero and that no overflow will ever occur.

## Examples

For the signed types:

```rust
assert_eq!(0i64.midpoint(4), 2);
assert_eq!((-1i64).midpoint(2), 0);
assert_eq!((-7i64).midpoint(0), -3);
assert_eq!(0i64.midpoint(-7), -3);
assert_eq!(0i64.midpoint(7), 3);
```

For the unsigned types:

```rust
assert_eq!(0u64.midpoint(4), 2);
assert_eq!(1u64.midpoint(4), 2);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L403).
