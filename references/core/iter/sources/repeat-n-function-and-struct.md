# `std::iter::repeat_n` and `RepeatN`: a fixed number of copies

## `repeat_n`

```rust
pub fn repeat_n<T: Clone>(element: T, count: usize) -> RepeatN<T>
```

`std::iter::repeat_n`, also `core::iter::repeat_n`. Stable since 1.82.0.

Creates a new iterator that repeats a single element a given number of times.

The `repeat_n()` function repeats a single value exactly `n` times.

This is very similar to using [`repeat()`](repeat-function.md) with [`Iterator::take()`](../iterator-trait/adapting/take.md),
but `repeat_n()` can return the original value, rather than always cloning.

### Examples

Basic usage:

```rust
use std::iter;

// four of the number four:
let mut four_fours = iter::repeat_n(4, 4);

assert_eq!(Some(4), four_fours.next());
assert_eq!(Some(4), four_fours.next());
assert_eq!(Some(4), four_fours.next());
assert_eq!(Some(4), four_fours.next());

// no more fours
assert_eq!(None, four_fours.next());
```

For non-`Copy` types,

```rust
use std::iter;

let v: Vec<i32> = Vec::with_capacity(123);
let mut it = iter::repeat_n(v, 5);

for i in 0..4 {
    // It starts by cloning things
    let cloned = it.next().unwrap();
    assert_eq!(cloned.len(), 0);
    assert_eq!(cloned.capacity(), 0);
}

// ... but the last item is the original one
let last = it.next().unwrap();
assert_eq!(last.len(), 0);
assert_eq!(last.capacity(), 123);

// ... and now we're done
assert_eq!(None, it.next());
```

## `RepeatN` struct

```rust
pub struct RepeatN<A> { /* private fields */ }
```

`std::iter::RepeatN`, also `core::iter::RepeatN`. Stable since 1.82.0.

An iterator that repeats an element an exact number of times.

This `struct` is created by the [`repeat_n()`](#repeat_n) function.
See its documentation for more.

### `Default` for `RepeatN<A>`

```rust
impl<A> Default for RepeatN<A>
```

Stable since 1.97.0.

Creates an empty iterator, like [`repeat_n(value, 0)`](#repeat_n)
but without needing any such value at hand.

### Trait implementations

```rust
impl<A: Clone> Clone for RepeatN<A>
impl<A: Debug> Debug for RepeatN<A>
impl<A> Default for RepeatN<A>
impl<A: Clone> Iterator for RepeatN<A>
impl<A: Clone> ExactSizeIterator for RepeatN<A>
impl<A: Clone> DoubleEndedIterator for RepeatN<A>
impl<A: Clone> FusedIterator for RepeatN<A>
impl<A: Clone> TrustedLen for RepeatN<A>
```

Source: [`repeat_n.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/repeat_n.rs#L59).
