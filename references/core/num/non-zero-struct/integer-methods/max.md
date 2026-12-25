# `NonZero` integers: `MAX`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `MAX`

For the signed types:

```rust
pub const MAX: Self
```

`impl NonZero<i64>`. Stable since 1.70.0.

The largest value that can be represented by this non-zero
integer type,
equal to [`i64::MAX`](../../../primitive-types/integer-types/max.md#max).

Note: While most integer types are defined for every whole
number between `MIN` and `MAX`, signed non-zero integers are
a special case. They have a "gap" at 0.

For the unsigned types:

```rust
pub const MAX: Self
```

`impl NonZero<u64>`. Stable since 1.70.0.

The largest value that can be represented by this non-zero
integer type,
equal to [`u64::MAX`](../../../primitive-types/integer-types/max.md#max).

### Examples

```rust
# use std::num::NonZero;
#
assert_eq!(NonZero::<i64>::MAX.get(), i64::MAX);
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
