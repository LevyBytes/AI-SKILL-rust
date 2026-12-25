# Integer types: division that clamps on overflow with `saturating_div`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_div(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.58.0; const since 1.58.0.

Saturating integer division. Computes `self / rhs`, saturating at the
numeric bounds instead of overflowing.

## Panics

This function will panic if `rhs` is zero.

## Examples

For the signed types:

```rust
assert_eq!(5i64.saturating_div(2), 2);
assert_eq!(i64::MAX.saturating_div(-1), i64::MIN + 1);
assert_eq!(i64::MIN.saturating_div(-1), i64::MAX);

```

For the unsigned types:

```rust
assert_eq!(5u64.saturating_div(2), 2);

```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
