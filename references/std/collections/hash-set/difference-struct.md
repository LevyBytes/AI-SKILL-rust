# `std::collections::hash_set::Difference` struct

```rust
#[must_use = "this returns the difference as an iterator, without modifying either input set"]
pub struct Difference<'a, T: 'a, S: 'a, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_set::Difference`. Stable since 1.0.0.

A lazy iterator producing elements in the difference of `HashSet`s.

This `struct` is created by the [`difference`](hash-set-struct/difference-and-sub.md#difference) method on [`HashSet`](hash-set-struct/hash-set-struct.md).
See its documentation for more.

## Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([4, 2, 3, 4]);

let mut difference = a.difference(&b);
```

## Trait implementations

```rust
impl<T, S, A: Allocator> Clone for Difference<'_, T, S, A>
impl<'a, T, S, A> Iterator for Difference<'a, T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator
impl<T, S, A> FusedIterator for Difference<'_, T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator
impl<T, S, A> Debug for Difference<'_, T, S, A> where T: Debug + Eq + Hash, S: BuildHasher, A: Allocator
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1589).
