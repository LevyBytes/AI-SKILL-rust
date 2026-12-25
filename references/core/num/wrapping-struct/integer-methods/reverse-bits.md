# `Wrapping` integers: `reverse_bits`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn reverse_bits(self) -> Self
```

`impl Wrapping<i64>`. Stable since 1.37.0; const since 1.37.0.

Reverses the bit pattern of the integer.

## Examples

Please note that this example is shared among integer types, which is why `i16`
is used.

Basic usage:

```rust
use std::num::Wrapping;

let n = Wrapping(0b0000000_01010101i16);
assert_eq!(n, Wrapping(85));

let m = n.reverse_bits();

assert_eq!(m.0 as u16, 0b10101010_00000000);
assert_eq!(m, Wrapping(-22016));
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
