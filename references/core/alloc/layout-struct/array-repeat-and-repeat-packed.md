# `Layout`: repeated elements with `array`, `repeat` and `repeat_packed`

## `repeat`

```rust
pub const fn repeat(&self, n: usize) -> Result<(Self, usize), LayoutError>
```

`impl Layout`. Stable since 1.95.0; const since 1.95.0.

Creates a layout describing the record for `n` instances of
`self`, with a suitable amount of padding between each to
ensure that each instance is given its requested size and
alignment. On success, returns `(k, offs)` where `k` is the
layout of the array and `offs` is the distance between the start
of each element in the array.

Does not include padding after the trailing element.

(That distance between elements is sometimes known as "stride".)

On arithmetic overflow, returns `LayoutError`.

### Examples

```rust
use std::alloc::Layout;

// All rust types have a size that's a multiple of their alignment.
let normal = Layout::from_size_align(12, 4).unwrap();
let repeated = normal.repeat(3).unwrap();
assert_eq!(repeated, (Layout::from_size_align(36, 4).unwrap(), 12));

// But you can manually make layouts which don't meet that rule.
let padding_needed = Layout::from_size_align(6, 4).unwrap();
let repeated = padding_needed.repeat(3).unwrap();
assert_eq!(repeated, (Layout::from_size_align(22, 4).unwrap(), 8));

// Repeating an element zero times has zero size, but keeps the alignment (like `[T; 0]`)
let repeated = normal.repeat(0).unwrap();
assert_eq!(repeated, (Layout::from_size_align(0, 4).unwrap(), 12));
let repeated = padding_needed.repeat(0).unwrap();
assert_eq!(repeated, (Layout::from_size_align(0, 4).unwrap(), 8));
```

## `repeat_packed`

```rust
pub const fn repeat_packed(&self, n: usize) -> Result<Self, LayoutError>
```

`impl Layout`. Stable since 1.95.0; const since 1.95.0.

Creates a layout describing the record for `n` instances of
`self`, with no padding between each instance.

Note that, unlike `repeat`, `repeat_packed` does not guarantee
that the repeated instances of `self` will be properly
aligned, even if a given instance of `self` is properly
aligned. In other words, if the layout returned by
`repeat_packed` is used to allocate an array, it is not
guaranteed that all elements in the array will be properly
aligned.

On arithmetic overflow, returns `LayoutError`.

## `array`

```rust
pub const fn array<T>(n: usize) -> Result<Self, LayoutError>
```

`impl Layout`. Stable since 1.44.0; const since 1.85.0.

Creates a layout describing the record for a `[T; n]`.

On arithmetic overflow or when the total size would exceed
`isize::MAX`, returns `LayoutError`.

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L435).
