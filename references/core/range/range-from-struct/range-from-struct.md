# `std::range::RangeFrom` struct

`std::range::RangeFrom`, also `core::range::RangeFrom`.

```rust
pub struct RangeFrom<Idx> {
    pub start: Idx,
}
```

Stable since 1.96.0.

A range only bounded inclusively below.

The `RangeFrom` contains all values with `x >= start`.

*Note*: Overflow in the [`IntoIterator`](../../iter/into-iterator-trait.md) implementation (when the contained
data type reaches its numerical limit) is allowed to panic, wrap, or
saturate. This behavior is defined by the implementation of the [`Step`](../../iter/step-trait/step-trait.md)
trait. For primitive integers, this follows the normal rules, and respects
the overflow checks profile (panic in debug, wrap in release). Unlike
its legacy counterpart, the iterator will only panic after yielding the
maximum value when overflow checks are enabled.

## Examples

```rust
use core::range::RangeFrom;

assert_eq!(RangeFrom::from(2..), core::range::RangeFrom { start: 2 });
assert_eq!(2 + 3 + 4, RangeFrom::from(2..).into_iter().take(3).sum());
```

## Edition notes

It is planned that the syntax  `start..` will construct this
type in a future edition, but it does not do so today.

## Fields

- **`start: Idx`**: The lower bound of the range (inclusive).

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L490).
