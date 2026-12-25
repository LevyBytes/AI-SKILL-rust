# `BTreeSet`: `get`

```rust
pub fn get<Q>(&self, value: &Q) -> Option<&T>
where
    T: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.9.0.

Returns a reference to the element in the set, if any, that is equal to
the value.

The value may be any borrowed form of the set's element type,
but the ordering on the borrowed form *must* match the
ordering on the element type.

## Examples

```rust
use std::collections::BTreeSet;

let set = BTreeSet::from([1, 2, 3]);
assert_eq!(set.get(&2), Some(&2));
assert_eq!(set.get(&4), None);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L630).
