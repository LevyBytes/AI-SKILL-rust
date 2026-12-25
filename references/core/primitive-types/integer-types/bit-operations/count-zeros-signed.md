# Integer types: `count_zeros`, signed types

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `count_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn count_zeros(self) -> u32
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

Returns the number of zeros in the binary representation of `self`.

### Examples

```rust
assert_eq!(i64::MAX.count_zeros(), 1);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
