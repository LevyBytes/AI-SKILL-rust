# `HashSet`: `with_hasher`, `with_capacity_and_hasher` and `hasher`

## `with_hasher`

```rust
#[must_use]
pub const fn with_hasher(hasher: S) -> HashSet<T, S>
```

`impl<T, S> HashSet<T, S>`. Stable since 1.7.0; const since 1.85.0.

Creates a new empty hash set which will use the given hasher to hash
keys.

The hash set is also created with the default initial capacity.

Warning: `hasher` is normally randomly generated, and
is designed to allow `HashSet`s to be resistant to attacks that
cause many collisions and very poor performance. Setting it
manually using this function can expose a DoS attack vector.

The `hash_builder` passed should implement the [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md) trait for
the `HashSet` to be useful, see its documentation for details.

### Examples

```rust
use std::collections::HashSet;
use std::hash::RandomState;

let s = RandomState::new();
let mut set = HashSet::with_hasher(s);
set.insert(2);
```

## `with_capacity_and_hasher`

```rust
#[must_use]
pub fn with_capacity_and_hasher(capacity: usize, hasher: S) -> HashSet<T, S>
```

`impl<T, S> HashSet<T, S>`. Stable since 1.7.0.

Creates an empty `HashSet` with at least the specified capacity, using
`hasher` to hash the keys.

[How `capacity` relates to the space the hash set allocates](new-and-with-capacity.md#with_capacity).

Warning: `hasher` is normally randomly generated, and
is designed to allow `HashSet`s to be resistant to attacks that
cause many collisions and very poor performance. Setting it
manually using this function can expose a DoS attack vector.

The `hash_builder` passed should implement the [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md) trait for
the `HashSet` to be useful, see its documentation for details.

### Examples

```rust
use std::collections::HashSet;
use std::hash::RandomState;

let s = RandomState::new();
let mut set = HashSet::with_capacity_and_hasher(10, s);
set.insert(1);
```

## `hasher`

```rust
pub fn hasher(&self) -> &S
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Stable since 1.9.0.

Returns a reference to the set's [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md).

### Examples

```rust
use std::collections::HashSet;
use std::hash::RandomState;

let hasher = RandomState::new();
let set: HashSet<i32> = HashSet::with_hasher(hasher);
let hasher: &RandomState = set.hasher();
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L246).
