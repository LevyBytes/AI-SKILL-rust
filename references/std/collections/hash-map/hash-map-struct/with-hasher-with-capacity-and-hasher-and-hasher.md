# `HashMap`: `with_hasher`, `with_capacity_and_hasher` and `hasher`

## `with_hasher`

```rust
#[must_use]
pub const fn with_hasher(hash_builder: S) -> HashMap<K, V, S>
```

`impl<K, V, S> HashMap<K, V, S>`. Stable since 1.7.0; const since 1.85.0.

Creates an empty `HashMap` which will use the given hash builder to hash
keys.

The created map has the default initial capacity.

Warning: `hash_builder` is normally randomly generated, and
is designed to allow HashMaps to be resistant to attacks that
cause many collisions and very poor performance. Setting it
manually using this function can expose a DoS attack vector.

The `hash_builder` passed should implement the [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md) trait for
the `HashMap` to be useful, see its documentation for details.

### Examples

```rust
use std::collections::HashMap;
use std::hash::RandomState;

let s = RandomState::new();
let mut map = HashMap::with_hasher(s);
map.insert(1, 2);
```

## `with_capacity_and_hasher`

```rust
#[must_use]
pub fn with_capacity_and_hasher(capacity: usize, hasher: S) -> HashMap<K, V, S>
```

`impl<K, V, S> HashMap<K, V, S>`. Stable since 1.7.0.

Creates an empty `HashMap` with at least the specified capacity, using
`hasher` to hash the keys.

[How `capacity` relates to the space the hash map allocates](new-and-with-capacity.md#with_capacity).

Warning: `hasher` is normally randomly generated, and
is designed to allow HashMaps to be resistant to attacks that
cause many collisions and very poor performance. Setting it
manually using this function can expose a DoS attack vector.

The `hasher` passed should implement the [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md) trait for
the `HashMap` to be useful, see its documentation for details.

### Examples

```rust
use std::collections::HashMap;
use std::hash::RandomState;

let s = RandomState::new();
let mut map = HashMap::with_capacity_and_hasher(10, s);
map.insert(1, 2);
```

## `hasher`

```rust
pub fn hasher(&self) -> &S
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.9.0.

Returns a reference to the map's [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md).

### Examples

```rust
use std::collections::HashMap;
use std::hash::RandomState;

let hasher = RandomState::new();
let map: HashMap<i32, i32> = HashMap::with_hasher(hasher);
let hasher: &RandomState = map.hasher();
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L367).
