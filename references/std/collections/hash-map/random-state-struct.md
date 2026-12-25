# `std::collections::hash_map::RandomState` struct

```rust
pub struct RandomState { /* private fields */ }
```

`std::collections::hash_map::RandomState`, also `std::hash::RandomState`. Stable since 1.7.0.

`RandomState` is the default state for [`HashMap`](hash-map-struct/hash-map-struct.md) types.

A particular instance `RandomState` will create the same instances of
[`Hasher`](../../../core/hash/hasher-trait/hasher-trait.md), but the hashers created by two different `RandomState`
instances are unlikely to produce the same result for the same values.

## Examples

```rust
use std::collections::HashMap;
use std::hash::RandomState;

let s = RandomState::new();
let mut map = HashMap::with_hasher(s);
map.insert(1, 2);
```

## `new`

```rust
#[must_use]
pub fn new() -> RandomState
```

`impl RandomState`. Stable since 1.7.0.

Constructs a new `RandomState` that is initialized with random keys.

### Examples

```rust
use std::hash::RandomState;

let s = RandomState::new();
```

## `Default` for `RandomState`

```rust
impl Default for RandomState {
    fn default() -> RandomState;
}
```

Stable since 1.7.0.

Constructs a new `RandomState`.

## Trait implementations

```rust
impl Clone for RandomState
impl BuildHasher for RandomState
impl Default for RandomState
impl Debug for RandomState
```

Source: [`random.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/hash/random.rs#L35).
