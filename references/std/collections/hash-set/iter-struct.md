# `std::collections::hash_set::Iter` struct

```rust
pub struct Iter<'a, K: 'a> { /* private fields */ }
```

`std::collections::hash_set::Iter`. Stable since 1.0.0.

An iterator over the items of a `HashSet`.

This `struct` is created by the [`iter`](hash-set-struct/iter-and-into-iter.md#iter) method on [`HashSet`](hash-set-struct/hash-set-struct.md).
See its documentation for more.

## Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);

let mut iter = a.iter();
```

## Trait implementations

```rust
impl<K> Default for Iter<'_, K>
impl<K> Clone for Iter<'_, K>
impl<'a, K> Iterator for Iter<'a, K>
impl<K> ExactSizeIterator for Iter<'_, K>
impl<K> FusedIterator for Iter<'_, K>
impl<K: Debug> Debug for Iter<'_, K>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1440).
