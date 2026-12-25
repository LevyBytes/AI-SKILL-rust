# Unsigned integer types: adding a signed integer with `strict_add_signed`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

`i64` stands for the signed type of the same size.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_add_signed(self, rhs: i64) -> Self
```

`impl u64`. Stable since 1.91.0; const since 1.91.0.

Strict addition with a signed integer. Computes `self + rhs`,
panicking if overflow occurred.

## Panics

### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

## Examples

```rust
assert_eq!(1u64.strict_add_signed(2), 3);
```

The following panic because of overflow:

```rust,should_panic
let _ = 1u64.strict_add_signed(-2);
```

```rust,should_panic
let _ = (u64::MAX - 2).strict_add_signed(3);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
