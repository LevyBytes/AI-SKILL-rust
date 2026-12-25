# `std::ops::RangeFrom` struct

`std::ops::RangeFrom`, also `std::range::legacy::RangeFrom`, `core::ops::RangeFrom`, `core::range::legacy::RangeFrom`.

```rust
pub struct RangeFrom<Idx> {
    pub start: Idx,
}
```

Stable since 1.0.0.

A range only bounded inclusively below (`start..`).

The `RangeFrom` `start..` contains all values with `x >= start`.

*Note*: Overflow in the [`Iterator`](../../../iter/iterator-trait/iterator-trait-and-item.md) implementation (when the contained
data type reaches its numerical limit) is allowed to panic, wrap, or
saturate. This behavior is defined by the implementation of the [`Step`](../../../iter/step-trait/step-trait.md)
trait. For primitive integers, this follows the normal rules, and respects
the overflow checks profile (panic in debug, wrap in release). Note also
that overflow happens earlier than you might assume: the overflow happens
in the call to `next` that yields the maximum value, as the range must be
set to a state to yield the next value.

## Examples

The `start..` syntax is a `RangeFrom`:

```rust
assert_eq!((2..), std::ops::RangeFrom { start: 2 });
assert_eq!(2 + 3 + 4, (2..).take(3).sum());
```

```rust
let arr = [0, 1, 2, 3, 4];
assert_eq!(arr[ ..  ], [0, 1, 2, 3, 4]);
assert_eq!(arr[ .. 3], [0, 1, 2      ]);
assert_eq!(arr[ ..=3], [0, 1, 2, 3   ]);
assert_eq!(arr[1..  ], [   1, 2, 3, 4]); // This is a `RangeFrom`
assert_eq!(arr[1.. 3], [   1, 2      ]);
assert_eq!(arr[1..=3], [   1, 2, 3   ]);
```

## Fields

- **`start: Idx`**: The lower bound of the range (inclusive).

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L202).
