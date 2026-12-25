# Integer types: `unchecked_div_exact`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `unchecked_div_exact`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_div_exact(self, rhs: Self) -> Self
```

`impl i64`. Nightly-only: `exact_div`.

Unchecked integer division without remainder. Computes `self / rhs`.

### Safety

For the signed types:

This results in undefined behavior when `rhs == 0`, `self % rhs != 0`, or
`self == i64::MIN && rhs == -1`,
i.e. when [`checked_div_exact`](checked-div-exact.md#checked_div_exact) would return `None`.

For the unsigned types:

This results in undefined behavior when `rhs == 0` or `self % rhs != 0`,
i.e. when [`checked_div_exact`](checked-div-exact.md#checked_div_exact) would return `None`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
