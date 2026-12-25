# Integer types: multiplication that must not overflow with `strict_mul` and `unchecked_mul`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `strict_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_mul(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict integer multiplication. Computes `self * rhs`, panicking if
overflow occurred.

### Panics

#### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

### Examples

For the signed types:

```rust
assert_eq!(i64::MAX.strict_mul(1), i64::MAX);
```

For the unsigned types:

```rust
assert_eq!(5u64.strict_mul(1), 5);
```

For all these types:

The following panics because of overflow:

```rust,should_panic
let _ = i64::MAX.strict_mul(2);
```

## `unchecked_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_mul(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.79.0; const since 1.79.0.

Unchecked integer multiplication. Computes `self * rhs`, assuming overflow
cannot occur.

Calling `x.unchecked_mul(y)` is semantically equivalent to calling
`x.`[`checked_mul`](checked-mul-and-overflowing-mul.md#checked_mul)`(y).`[`unwrap_unchecked`](../../../option/option-enum/unwrap-unchecked.md)`()`.

If you're just trying to avoid the panic in debug mode, then **do not**
use this.  Instead, you're looking for [`wrapping_mul`](saturating-mul-and-wrapping-mul.md#wrapping_mul).

### Safety

For the signed types:

This results in undefined behavior when
`self * rhs > i64::MAX` or `self * rhs < i64::MIN`,
i.e. when [`checked_mul`](checked-mul-and-overflowing-mul.md#checked_mul) would return `None`.

For the unsigned types:

This results in undefined behavior when
`self * rhs > u64::MAX`,
i.e. when [`checked_mul`](checked-mul-and-overflowing-mul.md#checked_mul) would return `None`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
