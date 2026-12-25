# `std::slice::try_range` function

```rust
#[must_use]
pub fn try_range<R>(range: R, bounds: RangeTo<usize>) -> Option<Range<usize>>
where
    R: RangeBounds<usize>,
```

`std::slice::try_range`, also `core::slice::try_range`. Nightly-only: `slice_range`.

Performs bounds checking of a range without panicking.

This is a version of [`range()`](range-function.md) that returns [`None`](../option/option-enum/option-enum.md) instead of panicking.

## Examples

```rust
#![feature(slice_range)]

use std::slice;

let v = [10, 40, 30];
assert_eq!(Some(1..2), slice::try_range(1..2, ..v.len()));
assert_eq!(Some(0..2), slice::try_range(..2, ..v.len()));
assert_eq!(Some(1..3), slice::try_range(1.., ..v.len()));
```

Returns [`None`](../option/option-enum/option-enum.md) when [`Index::index`](../ops/index-trait.md#index) would panic:

```rust
#![feature(slice_range)]

use std::slice;

assert_eq!(None, slice::try_range(2..1, ..3));
assert_eq!(None, slice::try_range(1..4, ..3));
assert_eq!(None, slice::try_range(1..=usize::MAX, ..3));
```

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L936).
