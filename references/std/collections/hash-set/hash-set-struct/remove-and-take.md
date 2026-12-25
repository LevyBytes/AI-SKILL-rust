# `HashSet`: `remove` and `take`

## `remove`

```rust
pub fn remove<Q>(&mut self, value: &Q) -> bool
where
    T: Borrow<Q>,
    Q: Hash + Eq + ?Sized,
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Removes a value from the set. Returns whether the value was
present in the set.

The value may be any borrowed form of the set's value type, but
[`Hash`](../../../../core/hash/hash-trait/hash-trait.md) and [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) on the borrowed form *must* match those for
the value type.

### Examples

```rust
use std::collections::HashSet;

let mut set = HashSet::new();

set.insert(2);
assert_eq!(set.remove(&2), true);
assert_eq!(set.remove(&2), false);
```

## `take`

```rust
pub fn take<Q>(&mut self, value: &Q) -> Option<T>
where
    T: Borrow<Q>,
    Q: Hash + Eq + ?Sized,
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.9.0.

Removes and returns the value in the set, if any, that is equal to the given one.

The value may be any borrowed form of the set's value type, but
[`Hash`](../../../../core/hash/hash-trait/hash-trait.md) and [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) on the borrowed form *must* match those for
the value type.

### Examples

```rust
use std::collections::HashSet;

let mut set = HashSet::from([1, 2, 3]);
assert_eq!(set.take(&2), Some(2));
assert_eq!(set.take(&2), None);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1081).
