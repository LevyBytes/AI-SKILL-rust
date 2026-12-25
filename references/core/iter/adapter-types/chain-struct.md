# `std::iter::Chain` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Chain<A, B> { /* private fields */ }
```

`std::iter::Chain`, also `core::iter::Chain`. Stable since 1.0.0.

An iterator that links two iterators together, in a chain.

This `struct` is created by [`chain`](chain-function.md) or [`Iterator::chain`](../iterator-trait/adapting/chain.md). See their
documentation for more.

## Examples

```rust
use std::iter::Chain;
use std::slice::Iter;

let a1 = [1, 2, 3];
let a2 = [4, 5, 6];
let iter: Chain<Iter<'_, _>, Iter<'_, _>> = a1.iter().chain(a2.iter());
```

## `Default` for `Chain<A, B>`

```rust
impl<A: Default, B: Default> Default for Chain<A, B> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates a `Chain` from the default values for `A` and `B`.

```rust
# use core::iter::Chain;
# use core::slice;
# use std::collections::{btree_set, BTreeSet};
# use std::mem;
struct Foo<'a>(Chain<slice::Iter<'a, u8>, btree_set::Iter<'a, u8>>);

let set = BTreeSet::<u8>::new();
let slice: &[u8] = &[];
let mut foo = Foo(slice.iter().chain(set.iter()));

// take requires `Default`
let _: Chain<_, _> = mem::take(&mut foo.0);
```

## Trait implementations

```rust
impl<A: Clone, B: Clone> Clone for Chain<A, B>
impl<A: Debug, B: Debug> Debug for Chain<A, B>
impl<A, B> Iterator for Chain<A, B> where A: Iterator, B: Iterator<Item = A::Item>
impl<A, B> DoubleEndedIterator for Chain<A, B> where A: DoubleEndedIterator, B: DoubleEndedIterator<Item = A::Item>
impl<A, B> FusedIterator for Chain<A, B> where A: FusedIterator, B: FusedIterator<Item = A::Item>
impl<A, B> TrustedLen for Chain<A, B> where A: TrustedLen, B: TrustedLen<Item = A::Item>
impl<A: Default, B: Default> Default for Chain<A, B>
```

Source: [`chain.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/chain.rs#L23).
