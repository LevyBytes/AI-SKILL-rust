# Integer types: `div_exact`, signed types

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `div_exact`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_exact(self, rhs: Self) -> Option<Self>
```

`impl i64`. Nightly-only: `exact_div`.

Integer division without remainder. Computes `self / rhs`, returning `None` if `self % rhs != 0`.

### Panics

This function will panic  if `rhs == 0`.

#### Overflow behavior

On overflow, this function will panic if overflow checks are enabled (default in debug
mode) and wrap if overflow checks are disabled (default in release mode).

### Examples

For `i64` and `isize`:

```rust
#![feature(exact_div)]
assert_eq!(64i64.div_exact(2), Some(32));
assert_eq!(64i64.div_exact(32), Some(2));
assert_eq!((i64::MIN + 1).div_exact(-1), Some(9223372036854775807));
assert_eq!(65i64.div_exact(2), None);
```

For all these types:

```rust,should_panic
#![feature(exact_div)]
let _ = 64i64.div_exact(0);
```

```rust,should_panic
#![feature(exact_div)]
let _ = i64::MIN.div_exact(-1);
```

Examples for [`i8`, `i16`, `i32` and `i128`](div-exact-signed-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
