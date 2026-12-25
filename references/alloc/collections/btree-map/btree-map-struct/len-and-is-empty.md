# `BTreeMap`: counting entries with `len` and `is_empty`

## `len`

```rust
#[must_use]
pub fn len(&self) -> usize
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0; const is nightly-only: `const_btree_len`.

Returns the number of elements in the map.

### Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
assert_eq!(a.len(), 0);
a.insert(1, "a");
assert_eq!(a.len(), 1);
```

## `is_empty`

```rust
#[must_use]
pub fn is_empty(&self) -> bool
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0; const is nightly-only: `const_btree_len`.

Returns `true` if the map contains no elements.

### Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
assert!(a.is_empty());
a.insert(1, "a");
assert!(!a.is_empty());
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L2833).
