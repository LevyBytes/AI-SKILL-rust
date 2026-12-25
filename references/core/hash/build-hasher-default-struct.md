# `std::hash::BuildHasherDefault` struct

```rust
pub struct BuildHasherDefault<H>(/* private fields */);
```

`std::hash::BuildHasherDefault`, also `core::hash::BuildHasherDefault`. Stable since 1.7.0.

Used to create a default [`BuildHasher`](build-hasher-trait/build-hasher-trait-and-hasher-type.md) instance for types that implement
[`Hasher`](hasher-trait/hasher-trait.md) and [`Default`](../default-trait/default-trait.md).

`BuildHasherDefault<H>` can be used when a type `H` implements [`Hasher`](hasher-trait/hasher-trait.md) and
[`Default`](../default-trait/default-trait.md), and you need a corresponding [`BuildHasher`](build-hasher-trait/build-hasher-trait-and-hasher-type.md) instance, but none is
defined.

Any `BuildHasherDefault` is [zero-sized](../../unsafe-rust/data-layout/zero-sized-types-zsts.md#zero-sized-types-zsts). It can be created with
`default`. When using `BuildHasherDefault` with [`HashMap`](../../std/collections/hash-map/hash-map-struct/hash-map-struct.md) or
[`HashSet`](../../std/collections/hash-set/hash-set-struct/hash-set-struct.md), this doesn't need to be done, since they implement appropriate
[`Default`](../default-trait/default-trait.md) instances themselves.

## Examples

Using `BuildHasherDefault` to specify a custom [`BuildHasher`](build-hasher-trait/build-hasher-trait-and-hasher-type.md) for
[`HashMap`](../../std/collections/hash-map/hash-map-struct/hash-map-struct.md):

```rust
use std::collections::HashMap;
use std::hash::{BuildHasherDefault, Hasher};

#[derive(Default)]
struct MyHasher;

impl Hasher for MyHasher {
    fn write(&mut self, bytes: &[u8]) {
        // Your hashing algorithm goes here!
       unimplemented!()
    }

    fn finish(&self) -> u64 {
        // Your hashing algorithm goes here!
        unimplemented!()
    }
}

type MyBuildHasher = BuildHasherDefault<MyHasher>;

let hash_map = HashMap::<u32, u32, MyBuildHasher>::default();
```

## `new`

```rust
pub const fn new() -> Self
```

`impl<H> BuildHasherDefault<H>`. Stable since 1.85.0; const since 1.85.0.

Creates a new BuildHasherDefault for Hasher `H`.

## Trait implementations

```rust
impl<H> Debug for BuildHasherDefault<H>
impl<H: Default + Hasher> BuildHasher for BuildHasherDefault<H>
impl<H> Clone for BuildHasherDefault<H>
impl<H> Default for BuildHasherDefault<H>
impl<H> PartialEq for BuildHasherDefault<H>
impl<H> Eq for BuildHasherDefault<H>
```

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L752).
