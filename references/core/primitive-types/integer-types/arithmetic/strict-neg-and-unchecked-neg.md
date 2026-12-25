# Integer types: negation that must not overflow with `strict_neg` and `unchecked_neg`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `strict_neg`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_neg(self) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict negation. Computes `-self`, panicking if `self == MIN`.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_neg(self) -> Self
```

`impl u64`. Stable since 1.91.0; const since 1.91.0.

Strict negation. Computes `-self`, panicking unless `self == 0`.

Note that negating any positive integer will overflow.

### Panics

#### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

### Examples

For the signed types:

```rust
assert_eq!(5i64.strict_neg(), -5);
```

For the unsigned types:

```rust
assert_eq!(0u64.strict_neg(), 0);
```

For all these types:

The following panics because of overflow:

For the signed types:

```rust,should_panic
let _ = i64::MIN.strict_neg();
```

For the unsigned types:

```rust,should_panic
let _ = 1u64.strict_neg();
```

## `unchecked_neg`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_neg(self) -> Self
```

`impl i64`. Stable since 1.93.0; const since 1.93.0.

Unchecked negation. Computes `-self`, assuming overflow cannot occur.

### Safety

For the signed types:

This results in undefined behavior when
`self == i64::MIN`,
i.e. when [`checked_neg`](checked-neg-and-overflowing-neg.md#checked_neg) would return `None`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
