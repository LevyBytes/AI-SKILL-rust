# `core::index`: `Clamp` and `Last`

## `index` module

Module `core::index`. Nightly-only: `sliceindex_wrappers`.

Helper types for indexing slices.

## `Clamp` struct

```rust
pub struct Clamp<Idx>(pub Idx);
```

`core::index::Clamp`. Nightly-only: `sliceindex_wrappers`.

Clamps an index, guaranteeing that it will only access valid elements of the slice.

### Examples

```rust
#![feature(sliceindex_wrappers)]

use core::index::Clamp;

let s: &[usize] = &[0, 1, 2, 3];

assert_eq!(&3, &s[Clamp(6)]);
assert_eq!(&[1, 2, 3], &s[Clamp(1..6)]);
assert_eq!(&[] as &[usize], &s[Clamp(5..6)]);
assert_eq!(&[0, 1, 2, 3], &s[Clamp(..6)]);
assert_eq!(&[0, 1, 2, 3], &s[Clamp(..=6)]);
assert_eq!(&[] as &[usize], &s[Clamp(6..)]);
```

### Trait implementations

```rust
impl<Idx: Debug> Debug for Clamp<Idx>
impl<T> SliceIndex<[T]> for Clamp<usize>
impl<T> SliceIndex<[T]> for Clamp<Range<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeInclusive<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeFrom<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeTo<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeToInclusive<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeFull>
```

## `Last` struct

```rust
pub struct Last;
```

`core::index::Last`. Nightly-only: `sliceindex_wrappers`.

Always accesses the last element of the slice.

### Examples

```rust
#![feature(sliceindex_wrappers)]
#![feature(slice_index_methods)]

use core::index::Last;
use core::slice::SliceIndex;

let s = &[0, 1, 2, 3];

assert_eq!(&3, &s[Last]);
assert_eq!(None, Last.get(&[] as &[usize]));

```

### Trait implementations

```rust
impl Debug for Last
impl<T> SliceIndex<[T]> for Last
```

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/index.rs).
