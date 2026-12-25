# `[MaybeUninit<T>]`: `write_iter`

```rust
pub fn write_iter<I>(&mut self, it: I) -> (&mut [T], &mut [MaybeUninit<T>])
where
    I: IntoIterator<Item = T>,
```

`impl<T> [MaybeUninit<T>]`. Nightly-only: `maybe_uninit_fill`.

Fills a slice with elements yielded by an iterator until either all elements have been
initialized or the iterator is empty.

Returns two slices. The first slice contains the initialized portion of the original slice.
The second slice is the still-uninitialized remainder of the original slice.

## Panics

This function panics if the iterator's `next` function panics.

If such a panic occurs, any elements previously initialized during this operation will be
dropped.

## Examples

Completely filling the slice:

```rust
#![feature(maybe_uninit_fill)]
use std::mem::MaybeUninit;

let mut buf = [const { MaybeUninit::uninit() }; 5];

let iter = [1, 2, 3].into_iter().cycle();
let (initialized, remainder) = buf.write_iter(iter);

assert_eq!(initialized, &mut [1, 2, 3, 1, 2]);
assert_eq!(remainder.len(), 0);
```

Partially filling the slice:

```rust
#![feature(maybe_uninit_fill)]
use std::mem::MaybeUninit;

let mut buf = [const { MaybeUninit::uninit() }; 5];
let iter = [1, 2];
let (initialized, remainder) = buf.write_iter(iter);

assert_eq!(initialized, &mut [1, 2]);
assert_eq!(remainder.len(), 3);
```

Checking an iterator after filling a slice:

```rust
#![feature(maybe_uninit_fill)]
use std::mem::MaybeUninit;

let mut buf = [const { MaybeUninit::uninit() }; 3];
let mut iter = [1, 2, 3, 4, 5].into_iter();
let (initialized, remainder) = buf.write_iter(iter.by_ref());

assert_eq!(initialized, &mut [1, 2, 3]);
assert_eq!(remainder.len(), 0);
assert_eq!(iter.as_slice(), &[4, 5]);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1453).
