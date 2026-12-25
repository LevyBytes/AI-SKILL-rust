# `HashSet`: `contains` and `get`

## `contains`

```rust
pub fn contains<Q>(&self, value: &Q) -> bool
where
    T: Borrow<Q>,
    Q: Hash + Eq + ?Sized,
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Returns `true` if the set contains a value.

The value may be any borrowed form of the set's value type, but
[`Hash`](../../../../core/hash/hash-trait/hash-trait.md) and [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) on the borrowed form *must* match those for
the value type.

### Examples

```rust
use std::collections::HashSet;

let set = HashSet::from([1, 2, 3]);
assert_eq!(set.contains(&1), true);
assert_eq!(set.contains(&4), false);
```

## `get`

```rust
pub fn get<Q>(&self, value: &Q) -> Option<&T>
where
    T: Borrow<Q>,
    Q: Hash + Eq + ?Sized,
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.9.0.

Returns a reference to the value in the set, if any, that is equal to the given value.

The value may be any borrowed form of the set's value type, but
[`Hash`](../../../../core/hash/hash-trait/hash-trait.md) and [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) on the borrowed form *must* match those for
the value type.

### Examples

```rust
use std::collections::HashSet;

let set = HashSet::from([1, 2, 3]);
assert_eq!(set.get(&2), Some(&2));
assert_eq!(set.get(&4), None);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L806).
