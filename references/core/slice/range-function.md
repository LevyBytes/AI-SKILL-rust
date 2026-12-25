# `std::slice::range` function

```rust
#[must_use]
pub const fn range<R>(range: R, bounds: RangeTo<usize>) -> Range<usize>
where
    R: RangeBounds<usize>,
```

`std::slice::range`, also `core::slice::range`. Nightly-only: `slice_range`; const is nightly-only: `const_range`.

Performs bounds checking of a range.

This method is similar to [`Index::index`](../ops/index-trait.md#index) for slices, but it returns a
[`Range`](../ops/ranges/range-struct/range-struct.md) equivalent to `range`. You can use this method to turn any range
into `start` and `end` values.

`bounds` is the range of the slice to use for bounds checking. It should
be a [`RangeTo`](../ops/ranges/range-to-struct/range-to-struct.md) range that ends at the length of the slice.

The returned [`Range`](../ops/ranges/range-struct/range-struct.md) is safe to pass to [`slice::get_unchecked`](../primitive-types/slice-type/element-access/get-unchecked-and-get-unchecked-mut.md#get_unchecked) and
[`slice::get_unchecked_mut`](../primitive-types/slice-type/element-access/get-unchecked-and-get-unchecked-mut.md#get_unchecked_mut) for slices with the given range.

## Panics

Panics if `range` would be out of bounds.

## Examples

```rust
#![feature(slice_range)]

use std::slice;

let v = [10, 40, 30];
assert_eq!(1..2, slice::range(1..2, ..v.len()));
assert_eq!(0..2, slice::range(..2, ..v.len()));
assert_eq!(1..3, slice::range(1.., ..v.len()));
```

Panics when [`Index::index`](../ops/index-trait.md#index) would panic:

```rust,should_panic
#![feature(slice_range)]

use std::slice;

let _ = slice::range(2..1, ..3);
```

```rust,should_panic
#![feature(slice_range)]

use std::slice;

let _ = slice::range(1..4, ..3);
```

```rust,should_panic
#![feature(slice_range)]

use std::slice;

let _ = slice::range(1..=usize::MAX, ..3);
```

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L896).
