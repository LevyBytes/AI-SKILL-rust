# `std::collections::hash_set::Union` struct

```rust
#[must_use = "this returns the union as an iterator, without modifying either input set"]
pub struct Union<'a, T: 'a, S: 'a, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_set::Union`. Stable since 1.0.0.

A lazy iterator producing elements in the union of `HashSet`s.

This `struct` is created by the [`union`](hash-set-struct/union-and-bit-or.md#union) method on [`HashSet`](hash-set-struct/hash-set-struct.md).
See its documentation for more.

## Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([4, 2, 3, 4]);

let mut union_iter = a.union(&b);
```

## Trait implementations

```rust
impl<T, S, A: Allocator> Clone for Union<'_, T, S, A>
impl<T, S, A: Allocator> FusedIterator for Union<'_, T, S, A> where T: Eq + Hash, S: BuildHasher
impl<T, S, A> Debug for Union<'_, T, S, A> where T: Debug + Eq + Hash, S: BuildHasher, A: Allocator
impl<'a, T, S, A> Iterator for Union<'a, T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1650).
