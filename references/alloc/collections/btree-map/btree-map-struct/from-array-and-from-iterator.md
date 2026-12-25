# `BTreeMap`: building a map from an array or iterator of pairs

## `FromIterator<(K, V)>` for `BTreeMap<K, V>`

```rust
impl<K: Ord, V> FromIterator<(K, V)> for BTreeMap<K, V> {
    fn from_iter<I: IntoIterator<Item = (K, V)>>(iter: I) -> BTreeMap<K, V>;
}
```

Stable since 1.0.0.

Constructs a `BTreeMap<K, V>` from an iterator of key-value pairs.

If the iterator produces any pairs with equal keys,
all but one of the corresponding values will be dropped.

## `From<[(K, V); N]>` for `BTreeMap<K, V>`

```rust
impl<K: Ord, V, const N: usize> From<[(K, V); N]> for BTreeMap<K, V> {
    fn from(arr: [(K, V); N]) -> Self;
}
```

Stable since 1.56.0.

Converts a `[(K, V); N]` into a `BTreeMap<K, V>`.

If any entries in the array have equal keys,
all but one of the corresponding values will be dropped.

```rust
use std::collections::BTreeMap;

let map1 = BTreeMap::from([(1, 2), (3, 4)]);
let map2: BTreeMap<_, _> = [(1, 2), (3, 4)].into();
assert_eq!(map1, map2);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L2548).
