# Unsigned integer types: adding a signed integer with `saturating_add_signed` and `wrapping_add_signed`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

`i64` stands for the signed type of the same size.

## `saturating_add_signed`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_add_signed(self, rhs: i64) -> Self
```

`impl u64`. Stable since 1.66.0; const since 1.66.0.

Saturating addition with a signed integer. Computes `self + rhs`,
saturating at the numeric bounds instead of overflowing.

### Examples

```rust
assert_eq!(1u64.saturating_add_signed(2), 3);
assert_eq!(1u64.saturating_add_signed(-2), 0);
assert_eq!((u64::MAX - 2).saturating_add_signed(4), u64::MAX);
```

## `wrapping_add_signed`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_add_signed(self, rhs: i64) -> Self
```

`impl u64`. Stable since 1.66.0; const since 1.66.0.

Wrapping (modular) addition with a signed integer. Computes
`self + rhs`, wrapping around at the boundary of the type.

### Examples

```rust
assert_eq!(1u64.wrapping_add_signed(2), 3);
assert_eq!(1u64.wrapping_add_signed(-2), u64::MAX);
assert_eq!((u64::MAX - 2).wrapping_add_signed(4), 1);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
