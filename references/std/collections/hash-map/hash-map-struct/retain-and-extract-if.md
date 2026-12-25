# `HashMap`: `retain` and `extract_if`

## `extract_if`

```rust
pub fn extract_if<F>(&mut self, pred: F) -> ExtractIf<'_, K, V, F, A>
where
    F: FnMut(&K, &mut V) -> bool,
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.88.0.

Creates an iterator which uses a closure to determine if an element (key-value pair) should be removed.

If the closure returns `true`, the element is removed from the map and
yielded. If the closure returns `false`, or panics, the element remains
in the map and will not be yielded.

The iterator also lets you mutate the value of each element in the
closure, regardless of whether you choose to keep or remove it.

If the returned `ExtractIf` is not exhausted, e.g. because it is dropped without iterating
or the iteration short-circuits, then the remaining elements will be retained.
Use [`retain`](#retain) with a negated predicate if you do not need the returned iterator.

### Examples

Splitting a map into even and odd keys, reusing the original map:

```rust
use std::collections::HashMap;

let mut map: HashMap<i32, i32> = (0..8).map(|x| (x, x)).collect();
let extracted: HashMap<i32, i32> = map.extract_if(|k, _v| k % 2 == 0).collect();

let mut evens = extracted.keys().copied().collect::<Vec<_>>();
let mut odds = map.keys().copied().collect::<Vec<_>>();
evens.sort();
odds.sort();

assert_eq!(evens, vec![0, 2, 4, 6]);
assert_eq!(odds, vec![1, 3, 5, 7]);
```

## `retain`

```rust
pub fn retain<F>(&mut self, f: F)
where
    F: FnMut(&K, &mut V) -> bool,
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.18.0.

Retains only the elements specified by the predicate.

In other words, remove all pairs `(k, v)` for which `f(&k, &mut v)` returns `false`.
The elements are visited in unsorted (and unspecified) order.

### Examples

```rust
use std::collections::HashMap;

let mut map: HashMap<i32, i32> = (0..8).map(|x| (x, x*10)).collect();
map.retain(|&k, _| k % 2 == 0);
assert_eq!(map.len(), 4);
```

### Performance

In the current implementation, this operation takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L815).
