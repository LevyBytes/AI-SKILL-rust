# `BTreeMap`: `append`

```rust
pub fn append(&mut self, other: &mut Self)
where
    K: Ord,
    A: Clone,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.11.0.

Moves all elements from `other` into `self`, leaving `other` empty.

If a key from `other` is already present in `self`, the respective
value from `self` will be overwritten with the respective value from `other`.
Similar to [`insert`](insert-and-try-insert.md#insert), though, the key is not overwritten,
which matters for types that can be `==` without being identical.

## Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
a.insert(1, "a");
a.insert(2, "b");
a.insert(3, "c"); // Note: Key (3) also present in b.

let mut b = BTreeMap::new();
b.insert(3, "d"); // Note: Key (3) also present in a.
b.insert(4, "e");
b.insert(5, "f");

a.append(&mut b);

assert_eq!(a.len(), 5);
assert_eq!(b.len(), 0);

assert_eq!(a[&1], "a");
assert_eq!(a[&2], "b");
assert_eq!(a[&3], "d"); // Note: "c" has been overwritten.
assert_eq!(a[&4], "e");
assert_eq!(a[&5], "f");
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L1237).
