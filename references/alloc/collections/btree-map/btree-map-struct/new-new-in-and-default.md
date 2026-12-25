# `BTreeMap`: creating an empty map with `new`, `new_in` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> BTreeMap<K, V>
```

`impl<K, V> BTreeMap<K, V>`. Stable since 1.0.0; const since 1.66.0.

Makes a new, empty `BTreeMap`.

Does not allocate anything on its own.

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();

// entries can now be inserted into the empty map
map.insert(1, "a");
```

## `new_in`

```rust
#[must_use]
pub const fn new_in(alloc: A) -> BTreeMap<K, V, A>
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Nightly-only: `btreemap_alloc`.

Makes a new empty BTreeMap with a reasonable choice for B.

### Examples

```rust
# #![feature(btreemap_alloc)]

use std::collections::BTreeMap;
use std::alloc::Global;

let map: BTreeMap<i32, i32> = BTreeMap::new_in(Global);
```

## `Default` for `BTreeMap<K, V>`

```rust
impl<K, V> Default for BTreeMap<K, V> {
    fn default() -> BTreeMap<K, V>;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Creates an empty `BTreeMap`.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L653).
