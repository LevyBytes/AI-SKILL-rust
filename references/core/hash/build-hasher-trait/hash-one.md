# `BuildHasher`: `hash_one`

```rust
fn hash_one<T: Hash>(&self, x: T) -> u64
where
    Self: Sized,
    Self::Hasher: Hasher,
```

Provided. Stable since 1.71.0.

Calculates the hash of a single value.

This is intended as a convenience for code which *consumes* hashes, such
as the implementation of a hash table or in unit tests that check
whether a custom [`Hash`](../hash-trait/hash-trait.md) implementation behaves as expected.

This must not be used in any code which *creates* hashes, such as in an
implementation of [`Hash`](../hash-trait/hash-trait.md).  The way to create a combined hash of
multiple values is to call [`Hash::hash`](../hash-trait/hash-and-hash-slice.md#hash) multiple times using the same
[`Hasher`](../hasher-trait/hasher-trait.md), not to call this method repeatedly and combine the results.

## Example

```rust
use std::cmp::{max, min};
use std::hash::{BuildHasher, Hash, Hasher};
struct OrderAmbivalentPair<T: Ord>(T, T);
impl<T: Ord + Hash> Hash for OrderAmbivalentPair<T> {
    fn hash<H: Hasher>(&self, hasher: &mut H) {
        min(&self.0, &self.1).hash(hasher);
        max(&self.0, &self.1).hash(hasher);
    }
}

// Then later, in a `#[test]` for the type...
let bh = std::hash::RandomState::new();
assert_eq!(
    bh.hash_one(OrderAmbivalentPair(1, 2)),
    bh.hash_one(OrderAmbivalentPair(2, 1))
);
assert_eq!(
    bh.hash_one(OrderAmbivalentPair(10, 2)),
    bh.hash_one(&OrderAmbivalentPair(2, 10))
);
```

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L695).
