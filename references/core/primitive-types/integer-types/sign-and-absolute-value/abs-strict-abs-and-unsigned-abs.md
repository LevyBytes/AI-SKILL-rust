# Signed integer types: absolute value with `abs`, `strict_abs` and `unsigned_abs`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn abs(self) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

Computes the absolute value of `self`.

### Overflow behavior

The absolute value of
`i64::MIN`
cannot be represented as an
`i64`,
and attempting to calculate it will cause an overflow. This means
that code in debug mode will trigger a panic on this case and
optimized code will return
`i64::MIN`
without a panic. If you do not want this behavior, consider
using [`unsigned_abs`](#unsigned_abs) instead.

### Examples

```rust
assert_eq!(10i64.abs(), 10);
assert_eq!((-10i64).abs(), 10);
```

## `strict_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_abs(self) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict absolute value. Computes `self.abs()`, panicking if
`self == MIN`.

### Panics

#### Overflow behavior

This function will always panic on overflow, regardless of whether overflow checks are enabled.

### Examples

```rust
assert_eq!((-5i64).strict_abs(), 5);
```

The following panics because of overflow:

```rust,should_panic
let _ = i64::MIN.strict_abs();
```

## `unsigned_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn unsigned_abs(self) -> u64
```

`impl i64`. Stable since 1.51.0; const since 1.51.0.

Computes the absolute value of `self` without any wrapping
or panicking.

### Examples

```rust
assert_eq!(100i64.unsigned_abs(), 100u64);
assert_eq!((-100i64).unsigned_abs(), 100u64);
assert_eq!((-128i8).unsigned_abs(), 128u8);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
