# `NonZero` unsigned integers: `checked_add` and `saturating_add`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `checked_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_add(self, other: u64) -> Option<Self>
```

`impl NonZero<u64>`. Stable since 1.64.0; const since 1.64.0.

Adds an unsigned integer to a non-zero value.
Checks for overflow and returns [`None`](../../../option/option-enum/option-enum.md) on overflow.
As a consequence, the result cannot wrap to zero.

### Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let one = NonZero::new(1u64)?;
let two = NonZero::new(2u64)?;
let max = NonZero::new(u64::MAX)?;

assert_eq!(Some(two), one.checked_add(1));
assert_eq!(None, max.checked_add(1));
# Some(())
# }
```

## `saturating_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_add(self, other: u64) -> Self
```

`impl NonZero<u64>`. Stable since 1.64.0; const since 1.64.0.

For `u8`:

Adds an unsigned integer to a non-zero value.
Return [`NonZero::<u8>::MAX`](max.md#max) on overflow.

For `u16`, `u32`, `u64`, `u128` and `usize`:

Adds an unsigned integer to a non-zero value.
Return [`NonZero::<u64>::MAX`](max.md#max) on overflow.

### Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let one = NonZero::new(1u64)?;
let two = NonZero::new(2u64)?;
let max = NonZero::new(u64::MAX)?;

assert_eq!(two, one.saturating_add(1));
assert_eq!(max, max.saturating_add(1));
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
