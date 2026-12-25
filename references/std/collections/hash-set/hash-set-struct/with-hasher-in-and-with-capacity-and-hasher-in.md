# `HashSet`: `with_hasher_in` and `with_capacity_and_hasher_in`

## `with_hasher_in`

```rust
#[must_use]
pub fn with_hasher_in(hasher: S, alloc: A) -> HashSet<T, S, A>
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Nightly-only: `allocator_ext`.

Creates a new empty hash set which will use the given hasher to hash
keys and will allocate memory using the provided allocator.

The hash set is also created with the default initial capacity.

Warning: `hasher` is normally randomly generated, and
is designed to allow `HashSet`s to be resistant to attacks that
cause many collisions and very poor performance. Setting it
manually using this function can expose a DoS attack vector.

The `hash_builder` passed should implement the [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md) trait for
the `HashSet` to be useful, see its documentation for details.

### Examples

```rust
# #![feature(allocator_ext)]
use std::alloc::Global;
use std::collections::HashSet;
use std::hash::RandomState;

let s = RandomState::new();
let set: HashSet<i32> = HashSet::with_hasher_in(s, Global);
```

## `with_capacity_and_hasher_in`

```rust
#[must_use]
pub fn with_capacity_and_hasher_in(
    capacity: usize,
    hasher: S,
    alloc: A,
) -> HashSet<T, S, A>
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Nightly-only: `allocator_ext`.

Creates an empty `HashSet` with at least the specified capacity, using
`hasher` to hash the keys and `alloc` to allocate memory.

[How `capacity` relates to the space the hash set allocates](new-and-with-capacity.md#with_capacity).

Warning: `hasher` is normally randomly generated, and
is designed to allow `HashSet`s to be resistant to attacks that
cause many collisions and very poor performance. Setting it
manually using this function can expose a DoS attack vector.

The `hash_builder` passed should implement the [`BuildHasher`](../../../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md) trait for
the `HashSet` to be useful, see its documentation for details.

### Examples

```rust
# #![feature(allocator_ext)]
use std::alloc::Global;
use std::collections::HashSet;
use std::hash::RandomState;

let s = RandomState::new();
let set: HashSet<i32> = HashSet::with_capacity_and_hasher_in(10, s, Global);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L311).
