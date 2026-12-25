# Integer types: addition that clamps or wraps with `saturating_add` and `wrapping_add`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `saturating_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_add(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.47.0.

For the signed types:

Saturating integer addition. Computes `self + rhs`, saturating at the numeric
bounds instead of overflowing.

For the unsigned types:

Saturating integer addition. Computes `self + rhs`, saturating at
the numeric bounds instead of overflowing.

### Examples

For the signed types:

```rust
assert_eq!(100i64.saturating_add(1), 101);
assert_eq!(i64::MAX.saturating_add(100), i64::MAX);
assert_eq!(i64::MIN.saturating_add(-1), i64::MIN);
```

For the unsigned types:

```rust
assert_eq!(100u64.saturating_add(1), 101);
assert_eq!(u64::MAX.saturating_add(127), u64::MAX);
```

## `wrapping_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_add(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

For the signed types:

Wrapping (modular) addition. Computes `self + rhs`, wrapping around at the
boundary of the type.

For the unsigned types:

Wrapping (modular) addition. Computes `self + rhs`,
wrapping around at the boundary of the type.

### Examples

For the signed types:

```rust
assert_eq!(100i64.wrapping_add(27), 127);
assert_eq!(i64::MAX.wrapping_add(2), i64::MIN + 1);
```

For the unsigned types:

```rust
assert_eq!(200u64.wrapping_add(55), 255);
assert_eq!(200u64.wrapping_add(u64::MAX), 199);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
