# `HashSet`: `retain` and `extract_if`

## `extract_if`

```rust
pub fn extract_if<F>(&mut self, pred: F) -> ExtractIf<'_, T, F, A>
where
    F: FnMut(&T) -> bool,
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Stable since 1.88.0.

Creates an iterator which uses a closure to determine if an element should be removed.

If the closure returns `true`, the element is removed from the set and
yielded. If the closure returns `false`, or panics, the element remains
in the set and will not be yielded.

If the returned `ExtractIf` is not exhausted, e.g. because it is dropped without iterating
or the iteration short-circuits, then the remaining elements will be retained.
Use [`retain`](#retain) with a negated predicate if you do not need the returned iterator.

### Examples

Splitting a set into even and odd values, reusing the original set:

```rust
use std::collections::HashSet;

let mut set: HashSet<i32> = (0..8).collect();
let extracted: HashSet<i32> = set.extract_if(|v| v % 2 == 0).collect();

let mut evens = extracted.into_iter().collect::<Vec<_>>();
let mut odds = set.into_iter().collect::<Vec<_>>();
evens.sort();
odds.sort();

assert_eq!(evens, vec![0, 2, 4, 6]);
assert_eq!(odds, vec![1, 3, 5, 7]);
```

## `retain`

```rust
pub fn retain<F>(&mut self, f: F)
where
    F: FnMut(&T) -> bool,
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Stable since 1.18.0.

Retains only the elements specified by the predicate.

In other words, remove all elements `e` for which `f(&e)` returns `false`.
The elements are visited in unsorted (and unspecified) order.

### Examples

```rust
use std::collections::HashSet;

let mut set = HashSet::from([1, 2, 3, 4, 5, 6]);
set.retain(|&k| k % 2 == 0);
assert_eq!(set, HashSet::from([2, 4, 6]));
```

### Performance

In the current implementation, this operation takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L490).
