# `HashMap`: `with_hasher_in` and `with_capacity_and_hasher_in`

## `with_hasher_in`

```rust
#[must_use]
pub fn with_hasher_in(hash_builder: S, alloc: A) -> Self
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Nightly-only: `allocator_ext`.

Creates an empty `HashMap` which will use the given hash builder and
allocator.

The created map has the default initial capacity.

Warning: `hash_builder` is normally randomly generated, and
is designed to allow HashMaps to be resistant to attacks that
cause many collisions and very poor performance. Setting it
manually using this function can expose a DoS attack vector.

The `hash_builder` passed should implement the [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md) trait for
the `HashMap` to be useful, see its documentation for details.

### Examples

```rust
#![feature(allocator_ext)]
use std::alloc::Global;
use std::collections::HashMap;
use std::hash::RandomState;

let s = RandomState::new();
let map: HashMap<i32, i32> = HashMap::with_hasher_in(s, Global);
```

## `with_capacity_and_hasher_in`

```rust
#[must_use]
pub fn with_capacity_and_hasher_in(capacity: usize, hash_builder: S, alloc: A) -> Self
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Nightly-only: `allocator_ext`.

Creates an empty `HashMap` with at least the specified capacity, using
`hasher` to hash the keys and `alloc` to allocate memory.

[How `capacity` relates to the space the hash map allocates](new-and-with-capacity.md#with_capacity).

Warning: `hasher` is normally randomly generated, and
is designed to allow HashMaps to be resistant to attacks that
cause many collisions and very poor performance. Setting it
manually using this function can expose a DoS attack vector.

The `hasher` passed should implement the [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md) trait for
the `HashMap` to be useful, see its documentation for details.

### Examples

```rust
#![feature(allocator_ext)]
use std::alloc::Global;
use std::collections::HashMap;
use std::hash::RandomState;

let s = RandomState::new();
let map: HashMap<i32, i32> = HashMap::with_capacity_and_hasher_in(10, s, Global);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L432).
