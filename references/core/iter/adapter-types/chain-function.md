# `std::iter::chain` function

```rust
pub fn chain<A, B>(a: A, b: B) -> Chain<A::IntoIter, B::IntoIter>
where
    A: IntoIterator,
    B: IntoIterator<Item = A::Item>,
```

`std::iter::chain`, also `core::iter::chain`. Stable since 1.91.0.

Converts the arguments to iterators and links them together, in a chain.

See the documentation of [`Iterator::chain`](../iterator-trait/adapting/chain.md) for more.

## Examples

```rust
use std::iter::chain;

let a = [1, 2, 3];
let b = [4, 5, 6];

let mut iter = chain(a, b);

assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), Some(3));
assert_eq!(iter.next(), Some(4));
assert_eq!(iter.next(), Some(5));
assert_eq!(iter.next(), Some(6));
assert_eq!(iter.next(), None);
```

Source: [`chain.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/chain.rs#L64).
