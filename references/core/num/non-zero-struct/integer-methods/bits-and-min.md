# `NonZero` integers: `BITS` and `MIN`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `BITS`

```rust
pub const BITS: u32 = i64::BITS
```

`impl NonZero<i64>`. Stable since 1.67.0.

The size of this non-zero integer type in bits.

This value is equal to [`i64::BITS`](../../../primitive-types/integer-types/bits.md#bits).

### Examples

```rust
# use std::num::NonZero;
#
assert_eq!(NonZero::<i64>::BITS, i64::BITS);
```

## `MIN`

For the signed types:

```rust
pub const MIN: Self
```

`impl NonZero<i64>`. Stable since 1.70.0.

The smallest value that can be represented by this non-zero
integer type,
equal to [`i64::MIN`](../../../primitive-types/integer-types/min.md#min).

Note: While most integer types are defined for every whole
number between `MIN` and `MAX`, signed non-zero integers are
a special case. They have a "gap" at 0.

For the unsigned types:

```rust
pub const MIN: Self
```

`impl NonZero<u64>`. Stable since 1.70.0.

The smallest value that can be represented by this non-zero
integer type, 1.

### Examples

For the signed types:

```rust
# use std::num::NonZero;
#
assert_eq!(NonZero::<i64>::MIN.get(), i64::MIN);
```

For the unsigned types:

```rust
# use std::num::NonZero;
#
assert_eq!(NonZero::<u64>::MIN.get(), 1u64);
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
