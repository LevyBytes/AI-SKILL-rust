# `NonZero` unsigned integers: logarithms with `ilog2` and `ilog10`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `ilog2`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn ilog2(self) -> u32
```

`impl NonZero<u64>`. Stable since 1.67.0; const since 1.67.0.

Returns the base 2 logarithm of the number, rounded down.

This is the same operation as
[`u64::ilog2`](../../../primitive-types/integer-types/powers-roots-and-logarithms/ilog2-and-checked-ilog2.md#ilog2),
except that it has no failure cases to worry about
since this value can never be zero.

Note that this is equivalent to [`highest_one`](highest-one-and-lowest-one.md#highest_one).

### Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
assert_eq!(NonZero::new(7u64)?.ilog2(), 2);
assert_eq!(NonZero::new(8u64)?.ilog2(), 3);
assert_eq!(NonZero::new(9u64)?.ilog2(), 3);
# Some(())
# }
```

## `ilog10`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn ilog10(self) -> u32
```

`impl NonZero<u64>`. Stable since 1.67.0; const since 1.67.0.

Returns the base 10 logarithm of the number, rounded down.

This is the same operation as
[`u64::ilog10`](../../../primitive-types/integer-types/powers-roots-and-logarithms/ilog10-and-checked-ilog10.md#ilog10),
except that it has no failure cases to worry about
since this value can never be zero.

### Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
assert_eq!(NonZero::new(99u64)?.ilog10(), 1);
assert_eq!(NonZero::new(100u64)?.ilog10(), 2);
assert_eq!(NonZero::new(101u64)?.ilog10(), 2);
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
