# Signed integer types: adding an unsigned integer with `saturating_add_unsigned` and `wrapping_add_unsigned`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `saturating_add_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_add_unsigned(self, rhs: u64) -> Self
```

`impl i64`. Stable since 1.66.0; const since 1.66.0.

Saturating addition with an unsigned integer. Computes `self + rhs`,
saturating at the numeric bounds instead of overflowing.

### Examples

```rust
assert_eq!(1i64.saturating_add_unsigned(2), 3);
assert_eq!(i64::MAX.saturating_add_unsigned(100), i64::MAX);
```

## `wrapping_add_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_add_unsigned(self, rhs: u64) -> Self
```

`impl i64`. Stable since 1.66.0; const since 1.66.0.

Wrapping (modular) addition with an unsigned integer. Computes
`self + rhs`, wrapping around at the boundary of the type.

### Examples

```rust
assert_eq!(100i64.wrapping_add_unsigned(27), 127);
assert_eq!(i64::MAX.wrapping_add_unsigned(2), i64::MIN + 1);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
