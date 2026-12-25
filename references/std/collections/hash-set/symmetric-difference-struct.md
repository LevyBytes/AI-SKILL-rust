# `std::collections::hash_set::SymmetricDifference` struct

```rust
#[must_use = "this returns the difference as an iterator, without modifying either input set"]
pub struct SymmetricDifference<'a, T: 'a, S: 'a, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_set::SymmetricDifference`. Stable since 1.0.0.

A lazy iterator producing elements in the symmetric difference of `HashSet`s.

This `struct` is created by the [`symmetric_difference`](hash-set-struct/symmetric-difference-and-bit-xor.md#symmetric_difference) method on
[`HashSet`](hash-set-struct/hash-set-struct.md). See its documentation for more.

## Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([4, 2, 3, 4]);

let mut intersection = a.symmetric_difference(&b);
```

## Trait implementations

```rust
impl<T, S, A: Allocator> Clone for SymmetricDifference<'_, T, S, A>
impl<'a, T, S, A> Iterator for SymmetricDifference<'a, T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator
impl<T, S, A> FusedIterator for SymmetricDifference<'_, T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator
impl<T, S, A> Debug for SymmetricDifference<'_, T, S, A> where T: Debug + Eq + Hash, S: BuildHasher, A: Allocator
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1621).
