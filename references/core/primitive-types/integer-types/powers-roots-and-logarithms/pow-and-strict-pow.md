# Integer types: exponentiation with `pow` and `strict_pow`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `pow`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn pow(self, exp: u32) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.50.0.

Raises self to the power of `exp`, using exponentiation by squaring.

### Examples

For the signed types:

```rust
let x: i64 = 2; // or any other integer type

assert_eq!(x.pow(5), 32);
assert_eq!(0_i64.pow(0), 1);
```

For the unsigned types:

```rust
assert_eq!(2u64.pow(5), 32);
assert_eq!(0_u64.pow(0), 1);
```

## `strict_pow`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_pow(self, exp: u32) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict exponentiation. Computes `self.pow(exp)`, panicking if
overflow occurred.

### Panics

#### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

### Examples

For the signed types:

```rust
assert_eq!(8i64.strict_pow(2), 64);
assert_eq!(0_i64.strict_pow(0), 1);
```

For the unsigned types:

```rust
assert_eq!(2u64.strict_pow(5), 32);
assert_eq!(0_u64.strict_pow(0), 1);
```

For all these types:

The following panics because of overflow:

```rust,should_panic
let _ = i64::MAX.strict_pow(2);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
