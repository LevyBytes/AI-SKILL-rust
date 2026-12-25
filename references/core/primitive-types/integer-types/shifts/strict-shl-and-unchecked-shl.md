# Integer types: left shift by an amount that must be in range with `strict_shl` and `unchecked_shl`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `strict_shl`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_shl(self, rhs: u32) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict shift left. Computes `self << rhs`, panicking if `rhs` is larger
than or equal to the number of bits in `self`.

### Panics

#### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

### Examples

```rust
assert_eq!(0x1i64.strict_shl(4), 0x10);
```

The following panics because of overflow:

For the signed types:

```rust,should_panic
let _ = 0x1i64.strict_shl(129);
```

For the unsigned types:

```rust,should_panic
let _ = 0x10u64.strict_shl(129);
```

## `unchecked_shl`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_shl(self, rhs: u32) -> Self
```

`impl i64`. Stable since 1.93.0; const since 1.93.0.

Unchecked shift left. Computes `self << rhs`, assuming that
`rhs` is less than the number of bits in `self`.

### Safety

This results in undefined behavior if `rhs` is larger than
or equal to the number of bits in `self`,
i.e. when [`checked_shl`](checked-shl-and-overflowing-shl.md#checked_shl) would return `None`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
