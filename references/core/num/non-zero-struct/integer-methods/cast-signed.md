# `NonZero` unsigned integers: `cast_signed`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

`i64` stands for the signed type of the same size.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn cast_signed(self) -> NonZero<i64>
```

`impl NonZero<u64>`. Stable since 1.87.0; const since 1.87.0.

Returns the bit pattern of `self` reinterpreted as a signed integer of the same size.

## Examples

```rust
# use std::num::NonZero;

let n = NonZero::<u64>::MAX;

assert_eq!(n.cast_signed(), NonZero::new(-1i64).unwrap());
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
