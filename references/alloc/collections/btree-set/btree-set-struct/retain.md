# `BTreeSet`: `retain`

```rust
pub fn retain<F>(&mut self, f: F)
where
    T: Ord,
    F: FnMut(&T) -> bool,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.53.0.

Retains only the elements specified by the predicate.

In other words, remove all elements `e` for which `f(&e)` returns `false`.
The elements are visited in ascending order.

## Examples

```rust
use std::collections::BTreeSet;

let mut set = BTreeSet::from([1, 2, 3, 4, 5, 6]);
// Keep only the even numbers.
set.retain(|&k| k % 2 == 0);
assert!(set.iter().eq([2, 4, 6].iter()));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1101).
