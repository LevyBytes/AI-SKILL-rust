# `HashMap`: `contains_key`

```rust
pub fn contains_key<Q>(&self, k: &Q) -> bool
where
    K: Borrow<Q>,
    Q: Hash + Eq + ?Sized,
```

`impl<K, V, S, A> HashMap<K, V, S, A> where K: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Returns `true` if the map contains a value for the specified key.

The key may be any borrowed form of the map's key type, but
[`Hash`](../../../../core/hash/hash-trait/hash-trait.md) and [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) on the borrowed form *must* match those for
the key type.

## Examples

```rust
use std::collections::HashMap;

let mut map = HashMap::new();
map.insert(1, "a");
assert_eq!(map.contains_key(&1), true);
assert_eq!(map.contains_key(&2), false);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1268).
