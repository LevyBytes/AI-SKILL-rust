# `Saturating` integers: `reverse_bits`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn reverse_bits(self) -> Self
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Reverses the bit pattern of the integer.

## Examples

Please note that this example is shared among integer types, which is why `i16`
is used.

```rust
use std::num::Saturating;

let n = Saturating(0b0000000_01010101i16);
assert_eq!(n, Saturating(85));

let m = n.reverse_bits();

assert_eq!(m.0 as u16, 0b10101010_00000000);
assert_eq!(m, Saturating(-22016));
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L891).
