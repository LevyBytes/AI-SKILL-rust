# `HashMap`: filling through `Default`, `From`, `FromIterator` and `Extend`

## `Default` for `HashMap<K, V, S>`

```rust
impl<K, V, S> Default for HashMap<K, V, S> where S: Default {
    fn default() -> HashMap<K, V, S>;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Creates an empty `HashMap<K, V, S>`, with the `Default` value for the hasher.

## `From<[(K, V); N]>` for `HashMap<K, V, RandomState>`

```rust
impl<K, V, const N: usize> From<[(K, V); N]> for HashMap<K, V, RandomState> where K: Eq + Hash {
    fn from(arr: [(K, V); N]) -> Self;
}
```

Stable since 1.56.0.

Converts a `[(K, V); N]` into a `HashMap<K, V>`.

If any entries in the array have equal keys,
all but one of the corresponding values will be dropped.

### Examples

```rust
use std::collections::HashMap;

let map1 = HashMap::from([(1, 2), (3, 4)]);
let map2: HashMap<_, _> = [(1, 2), (3, 4)].into();
assert_eq!(map1, map2);
```

## `FromIterator<(K, V)>` for `HashMap<K, V, S>`

```rust
impl<K, V, S> FromIterator<(K, V)> for HashMap<K, V, S> where K: Eq + Hash, S: BuildHasher + Default {
    fn from_iter<I: IntoIterator<Item = (K, V)>>(iter: I) -> HashMap<K, V, S>;
}
```

Stable since 1.0.0.

Constructs a `HashMap<K, V>` from an iterator of key-value pairs.

If the iterator produces any pairs with equal keys,
all but one of the corresponding values will be dropped.

## `Extend<(K, V)>` for `HashMap<K, V, S, A>`

```rust
impl<K, V, S, A> Extend<(K, V)> for HashMap<K, V, S, A> where K: Eq + Hash, S: BuildHasher, A: Allocator
```

Stable since 1.0.0.

Inserts all new key-values from the iterator and replaces values with existing
keys with new values returned from the iterator.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1488).
