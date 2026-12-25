# Unsigned integer types: `is_power_of_two`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use]
pub const fn is_power_of_two(self) -> bool
```

`impl u64`. Stable since 1.0.0; const since 1.32.0.

Returns `true` if and only if `self == 2^k` for some unsigned integer `k`.

## Examples

```rust
assert!(16u64.is_power_of_two());
assert!(!10u64.is_power_of_two());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
