# `std::collections::hash_set::ExtractIf` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed; use `retain` to remove and discard elements"]
pub struct ExtractIf<'a, K, F, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_set::ExtractIf`. Stable since 1.88.0.

A draining, filtering iterator over the items of a `HashSet`.

This `struct` is created by the [`extract_if`](hash-set-struct/retain-and-extract-if.md#extract_if) method on [`HashSet`](hash-set-struct/hash-set-struct.md).

## Examples

```rust
use std::collections::HashSet;

let mut a = HashSet::from([1, 2, 3]);

let mut extract_ifed = a.extract_if(|v| v % 2 == 0);
```

## Trait implementations

```rust
impl<K, F, A: Allocator> Iterator for ExtractIf<'_, K, F, A> where F: FnMut(&K) -> bool
impl<K, F, A: Allocator> FusedIterator for ExtractIf<'_, K, F, A> where F: FnMut(&K) -> bool
impl<K, F, A: Allocator> Debug for ExtractIf<'_, K, F, A> where K: Debug
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1528).
