# Integer types: right shift by an amount that must be in range with `strict_shr` and `unchecked_shr`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `strict_shr`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_shr(self, rhs: u32) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict shift right. Computes `self >> rhs`, panicking if `rhs` is
larger than or equal to the number of bits in `self`.

### Panics

#### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

### Examples

```rust
assert_eq!(0x10i64.strict_shr(4), 0x1);
```

The following panics because of overflow:

For the signed types:

```rust,should_panic
let _ = 0x10i64.strict_shr(128);
```

For the unsigned types:

```rust,should_panic
let _ = 0x10u64.strict_shr(129);
```

## `unchecked_shr`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_shr(self, rhs: u32) -> Self
```

`impl i64`. Stable since 1.93.0; const since 1.93.0.

Unchecked shift right. Computes `self >> rhs`, assuming that
`rhs` is less than the number of bits in `self`.

### Safety

This results in undefined behavior if `rhs` is larger than
or equal to the number of bits in `self`,
i.e. when [`checked_shr`](checked-shr-and-overflowing-shr.md#checked_shr) would return `None`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
