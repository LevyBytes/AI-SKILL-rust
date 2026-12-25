# `NonZero` signed integers: `cast_unsigned`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn cast_unsigned(self) -> NonZero<u64>
```

`impl NonZero<i64>`. Stable since 1.87.0; const since 1.87.0.

Returns the bit pattern of `self` reinterpreted as an unsigned integer of the same size.

## Examples

```rust
# use std::num::NonZero;

let n = NonZero::new(-1i64).unwrap();

assert_eq!(n.cast_unsigned(), NonZero::<u64>::MAX);
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
