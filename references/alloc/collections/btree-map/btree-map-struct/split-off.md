# `BTreeMap`: `split_off`

```rust
pub fn split_off<Q: ?Sized + Ord>(&mut self, key: &Q) -> Self
where
    K: Borrow<Q> + Ord,
    A: Clone,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.11.0.

Splits the collection into two at the given key. Returns everything after the given key,
including the key. If the key is not present, the split will occur at the nearest
greater key, or return an empty map if no such key exists.

## Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
a.insert(1, "a");
a.insert(2, "b");
a.insert(3, "c");
a.insert(17, "d");
a.insert(41, "e");

let b = a.split_off(&3);

assert_eq!(a.len(), 2);
assert_eq!(b.len(), 3);

assert_eq!(a[&1], "a");
assert_eq!(a[&2], "b");

assert_eq!(b[&3], "c");
assert_eq!(b[&17], "d");
assert_eq!(b[&41], "e");
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L1562).
