# `Saturating` integers: `pow`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn pow(self, exp: u32) -> Self
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Raises self to the power of `exp`, using exponentiation by squaring.

## Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(3i64).pow(4), Saturating(81));
```

Results that are too large are saturated:

```rust
use std::num::Saturating;

assert_eq!(Saturating(3i8).pow(5), Saturating(127));
assert_eq!(Saturating(3i8).pow(6), Saturating(127));
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L891).
