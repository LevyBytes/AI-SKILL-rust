# `Enumerate`: reading the position with `next_index`

```rust
pub fn next_index(&self) -> usize
```

`impl<I> Enumerate<I>`. Nightly-only: `next_index`.

Retrieve the current position of the iterator.

If the iterator has not advanced, the position returned will be 0.

The position may also exceed the bounds of the iterator to allow for calculating
the displacement of the iterator from following calls to [`Iterator::next`](../../iterator-trait/advancing/next.md).

## Examples

```rust
#![feature(next_index)]

let arr = ['a', 'b'];

let mut iter = arr.iter().enumerate();

assert_eq!(iter.next_index(), 0);
assert_eq!(iter.next(), Some((0, &'a')));

assert_eq!(iter.next_index(), 1);
assert_eq!(iter.next_index(), 1);
assert_eq!(iter.next(), Some((1, &'b')));

assert_eq!(iter.next_index(), 2);
assert_eq!(iter.next(), None);
assert_eq!(iter.next_index(), 2);
```

Source: [`enumerate.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/enumerate.rs#L56).
