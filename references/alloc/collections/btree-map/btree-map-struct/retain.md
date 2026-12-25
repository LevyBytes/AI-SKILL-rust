# `BTreeMap`: `retain`

```rust
pub fn retain<F>(&mut self, f: F)
where
    K: Ord,
    F: FnMut(&K, &mut V) -> bool,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.53.0.

Retains only the elements specified by the predicate.

In other words, remove all pairs `(k, v)` for which `f(&k, &mut v)` returns `false`.
The elements are visited in ascending key order.

## Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<i32, i32> = (0..8).map(|x| (x, x*10)).collect();
// Keep only the elements with even-numbered keys.
map.retain(|&k, _| k % 2 == 0);
assert!(map.into_iter().eq(vec![(0, 0), (2, 20), (4, 40), (6, 60)]));
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L1193).
