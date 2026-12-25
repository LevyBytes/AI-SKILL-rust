# `BTreeMap`: looking up a value with `get`, `get_mut` and `map[&key]`

## `get`

```rust
pub fn get<Q>(&self, key: &Q) -> Option<&V>
where
    K: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0.

Returns a reference to the value corresponding to the key.

[Lookup by a borrowed form of the key, whose ordering must match](contains-key.md).

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "a");
assert_eq!(map.get(&1), Some(&"a"));
assert_eq!(map.get(&2), None);
```

## `get_mut`

```rust
pub fn get_mut<Q>(&mut self, key: &Q) -> Option<&mut V>
where
    K: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0.

Returns a mutable reference to the value corresponding to the key.

[Lookup by a borrowed form of the key, whose ordering must match](contains-key.md).

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "a");
if let Some(x) = map.get_mut(&1) {
    *x = "b";
}
assert_eq!(map[&1], "b");
```

## `Index<&Q>` for `BTreeMap<K, V, A>`

```rust
impl<K, Q, V, A: AllocatorClone> Index<&Q> for BTreeMap<K, V, A> where K: Borrow<Q> + Ord, Q: Ord + ?Sized {
    fn index(&self, key: &Q) -> &V;
}
```

Stable since 1.0.0.

Returns a reference to the value corresponding to the supplied key.

### Panics

Panics if the key is not present in the `BTreeMap`.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L718).
