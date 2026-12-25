# Integer types: `strict_rem_euclid`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `strict_rem_euclid`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_rem_euclid(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.91.0; const since 1.91.0.

Strict Euclidean remainder. Computes `self.rem_euclid(rhs)`, panicking if
the division results in overflow.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_rem_euclid(self, rhs: Self) -> Self
```

`impl u64`. Stable since 1.91.0; const since 1.91.0.

Strict Euclidean modulo. Computes `self.rem_euclid(rhs)`.

Strict modulo calculation on unsigned types is just the regular
remainder calculation. There's no way overflow could ever happen.
This function exists so that all operations are accounted for in the
strict operations. Since, for the positive integers, all common
definitions of division are equal, this is exactly equal to
`self.strict_rem(rhs)`.

### Panics

This function will panic if `rhs` is zero.

#### Overflow behavior

For the signed types:

This function will always panic on overflow, regardless of whether overflow checks are enabled.

The only case where such an overflow can occur is `x % y` for `MIN / -1` on a
signed type (where [`MIN`](../min.md#min) is the negative minimal value), which is invalid due to implementation artifacts.

### Examples

For the signed types:

```rust
assert_eq!(5i64.strict_rem_euclid(2), 1);
```

The following panics because of division by zero:

```rust,should_panic
let _ = 5i64.strict_rem_euclid(0);
```

The following panics because of overflow:

```rust,should_panic
let _ = i64::MIN.strict_rem_euclid(-1);
```

For the unsigned types:

```rust
assert_eq!(100u64.strict_rem_euclid(10), 0);
```

The following panics because of division by zero:

```rust,should_panic
let _ = 5u64.strict_rem_euclid(0);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
