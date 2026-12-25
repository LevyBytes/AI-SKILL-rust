# Signed integer types: subtracting an unsigned integer with `strict_sub_unsigned`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_sub_unsigned(self, rhs: u64) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict subtraction with an unsigned integer. Computes `self - rhs`,
panicking if overflow occurred.

## Panics

### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

## Examples

```rust
assert_eq!(1i64.strict_sub_unsigned(2), -1);
```

The following panics because of overflow:

```rust,should_panic
let _ = (i64::MIN + 2).strict_sub_unsigned(3);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
