# `array::IntoIter`: `empty`

```rust
pub const fn empty() -> Self
```

`impl<T, const N: usize> IntoIter<T, N>`. Nightly-only: `array_into_iter_constructors`.

Creates an iterator over `T` which returns no elements.

If you just need an empty iterator, then use
[`iter::empty()`](../../iter/sources/empty-function-and-struct.md#empty) instead.
And if you need an empty array, use `[]`.

But this is useful when you need an `array::IntoIter<T, N>` *specifically*.

## Examples

```rust
#![feature(array_into_iter_constructors)]
use std::array::IntoIter;

let empty = IntoIter::<i32, 3>::empty();
assert_eq!(empty.len(), 0);
assert_eq!(empty.as_slice(), &[]);

let empty = IntoIter::<!, 200>::empty();
assert_eq!(empty.len(), 0);
```

`[1, 2].into_iter()` and `[].into_iter()` have different types

```should_fail,edition2021
#![feature(array_into_iter_constructors)]
use std::array::IntoIter;

pub fn get_bytes(b: bool) -> IntoIter<i8, 4> {
    if b {
        [1, 2, 3, 4].into_iter()
    } else {
        [].into_iter() // error[E0308]: mismatched types
    }
}
```

But using this method you can get an empty iterator of appropriate size:

```rust,edition2021
#![feature(array_into_iter_constructors)]
use std::array::IntoIter;

pub fn get_bytes(b: bool) -> IntoIter<i8, 4> {
    if b {
        [1, 2, 3, 4].into_iter()
    } else {
        IntoIter::empty()
    }
}

assert_eq!(get_bytes(true).collect::<Vec<_>>(), vec![1, 2, 3, 4]);
assert_eq!(get_bytes(false).collect::<Vec<_>>(), vec![]);
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/iter.rs#L211).
