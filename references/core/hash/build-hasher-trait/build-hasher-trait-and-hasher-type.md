# `std::hash::BuildHasher` trait and its `Hasher` type

## `std::hash::BuildHasher` trait

```rust
pub trait BuildHasher
```

`std::hash::BuildHasher`, also `core::hash::BuildHasher`.

Stable since 1.7.0.

A trait for creating instances of [`Hasher`](../hasher-trait/hasher-trait.md).

A `BuildHasher` is typically used (e.g., by [`HashMap`](../../../std/collections/hash-map/hash-map-struct/hash-map-struct.md)) to create
[`Hasher`](../hasher-trait/hasher-trait.md)s for each key such that they are hashed independently of one
another, since [`Hasher`](../hasher-trait/hasher-trait.md)s contain state.

For each instance of `BuildHasher`, the [`Hasher`](../hasher-trait/hasher-trait.md)s created by
[`build_hasher`](build-hasher-method.md) should be identical. That is, if the same stream of bytes
is fed into each hasher, the same output will also be generated.

### Examples

```rust
use std::hash::{BuildHasher, Hasher, RandomState};

let s = RandomState::new();
let mut hasher_1 = s.build_hasher();
let mut hasher_2 = s.build_hasher();

hasher_1.write_u32(8128);
hasher_2.write_u32(8128);

assert_eq!(hasher_1.finish(), hasher_2.finish());
```

## `Hasher`

```rust
type Hasher: Hasher
```

Required. Stable since 1.7.0.

Type of the hasher that will be created.

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L637).
