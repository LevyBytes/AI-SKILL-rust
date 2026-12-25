# Integer types: addition that must not overflow with `strict_add` and `unchecked_add`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `strict_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_add(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict integer addition. Computes `self + rhs`, panicking
if overflow occurred.

### Panics

#### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

### Examples

```rust
assert_eq!((i64::MAX - 2).strict_add(1), i64::MAX - 1);
```

The following panics because of overflow:

```rust,should_panic
let _ = (i64::MAX - 2).strict_add(3);
```

## `unchecked_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_add(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.79.0; const since 1.79.0.

Unchecked integer addition. Computes `self + rhs`, assuming overflow
cannot occur.

Calling `x.unchecked_add(y)` is semantically equivalent to calling
`x.`[`checked_add`](checked-add-and-overflowing-add.md#checked_add)`(y).`[`unwrap_unchecked`](../../../option/option-enum/unwrap-unchecked.md)`()`.

If you're just trying to avoid the panic in debug mode, then **do not**
use this.  Instead, you're looking for [`wrapping_add`](saturating-add-and-wrapping-add.md#wrapping_add).

### Safety

For the signed types:

This results in undefined behavior when
`self + rhs > i64::MAX` or `self + rhs < i64::MIN`,
i.e. when [`checked_add`](checked-add-and-overflowing-add.md#checked_add) would return `None`.

For the unsigned types:

This results in undefined behavior when
`self + rhs > u64::MAX`,
i.e. when [`checked_add`](checked-add-and-overflowing-add.md#checked_add) would return `None`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
