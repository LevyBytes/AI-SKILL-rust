# `NonZero` integers: runs of zero bits with `leading_zeros` and `trailing_zeros`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `leading_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn leading_zeros(self) -> u32
```

`impl NonZero<i64>`. Stable since 1.53.0; const since 1.53.0.

Returns the number of leading zeros in the binary representation of `self`.

On many architectures, this function can perform better than `leading_zeros()` on the underlying integer type, as special handling of zero can be avoided.

### Examples

For the signed types:

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::<i64>::new(-1i64)?;

assert_eq!(n.leading_zeros(), 0);
# Some(())
# }
```

For the unsigned types:

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::<u64>::new(u64::MAX)?;

assert_eq!(n.leading_zeros(), 0);
# Some(())
# }
```

## `trailing_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn trailing_zeros(self) -> u32
```

`impl NonZero<i64>`. Stable since 1.53.0; const since 1.53.0.

Returns the number of trailing zeros in the binary representation
of `self`.

On many architectures, this function can perform better than `trailing_zeros()` on the underlying integer type, as special handling of zero can be avoided.

### Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::<i64>::new(0b0101000)?;

assert_eq!(n.trailing_zeros(), 3);
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
