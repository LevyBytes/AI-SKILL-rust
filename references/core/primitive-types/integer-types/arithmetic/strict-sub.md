# Integer types: `strict_sub`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `strict_sub`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_sub(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict integer subtraction. Computes `self - rhs`, panicking if
overflow occurred.

### Panics

#### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

### Examples

For the signed types:

```rust
assert_eq!((i64::MIN + 2).strict_sub(1), i64::MIN + 1);
```

For the unsigned types:

```rust
assert_eq!(1u64.strict_sub(1), 0);
```

For all these types:

The following panics because of overflow:

For the signed types:

```rust,should_panic
let _ = (i64::MIN + 2).strict_sub(3);
```

For the unsigned types:

```rust,should_panic
let _ = 0u64.strict_sub(1);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
