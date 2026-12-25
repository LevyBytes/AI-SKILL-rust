# `std::collections::hash_set::Drain` struct

```rust
pub struct Drain<'a, K: 'a, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_set::Drain`. Stable since 1.0.0.

A draining iterator over the items of a `HashSet`.

This `struct` is created by the [`drain`](hash-set-struct/clear-and-drain.md#drain) method on [`HashSet`](hash-set-struct/hash-set-struct.md).
See its documentation for more.

## Examples

```rust
use std::collections::HashSet;

let mut a = HashSet::from([1, 2, 3]);

let mut drain = a.drain();
```

## Trait implementations

```rust
impl<'a, K, A: Allocator> Iterator for Drain<'a, K, A>
impl<K, A: Allocator> ExactSizeIterator for Drain<'_, K, A>
impl<K, A: Allocator> FusedIterator for Drain<'_, K, A>
impl<K: Debug, A: Allocator> Debug for Drain<'_, K, A>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1502).
