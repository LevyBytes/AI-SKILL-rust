# Unsigned integer types: `is_multiple_of`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use]
pub const fn is_multiple_of(self, rhs: Self) -> bool
```

`impl u64`. Stable since 1.87.0; const since 1.87.0.

Returns `true` if `self` is an integer multiple of `rhs`, and false otherwise.

This function is equivalent to `self % rhs == 0`, except that it will not panic
for `rhs == 0`. Instead, `0.is_multiple_of(0) == true`, and for any non-zero `n`,
`n.is_multiple_of(0) == false`.

## Examples

```rust
assert!(6_u64.is_multiple_of(2));
assert!(!5_u64.is_multiple_of(2));

assert!(0_u64.is_multiple_of(0));
assert!(!6_u64.is_multiple_of(0));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
