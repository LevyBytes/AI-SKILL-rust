# `DoubleEndedIterator`: `next_chunk_back`

```rust
fn next_chunk_back<const N: usize>(
    &mut self,
) -> Result<[Self::Item; N], IntoIter<Self::Item, N>>
where
    Self: Sized,
```

Provided. Nightly-only: `iter_next_chunk`.

Advances from the back of the iterator and returns an array containing the next
`N` values in sequence.

If there are not enough elements to fill the array then `Err` is returned
containing an iterator over the remaining elements.

Note: This is not equivalent to doing `iter.rev().next_chunk()` as this method
takes elements from the back of the iterator and preserves the order that the
elements were seen in the original iterator.

## Examples

Basic usage:

```rust
#![feature(iter_next_chunk)]

let mut iter = "lorem".chars();

assert_eq!(iter.next_chunk_back().unwrap(), ['e', 'm']);              // N is inferred as 2
assert_eq!(iter.next_chunk_back().unwrap(), ['l', 'o', 'r']);         // N is inferred as 3
assert_eq!(iter.next_chunk_back::<4>().unwrap_err().as_slice(), &[]); // N is explicitly 4
```

Split a string and get the last three items in sequence.

```rust
#![feature(iter_next_chunk)]

let quote = "not all those who wander are lost";
let [first, second, third] = quote.split_whitespace().next_chunk_back().unwrap();
assert_eq!(first, "wander");
assert_eq!(second, "are");
assert_eq!(third, "lost");
```

Source: [`double_ended.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/double_ended.rs#L137).
