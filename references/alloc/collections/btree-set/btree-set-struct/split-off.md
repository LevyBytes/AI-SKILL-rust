# `BTreeSet`: `split_off`

```rust
pub fn split_off<Q: ?Sized + Ord>(&mut self, value: &Q) -> Self
where
    T: Borrow<Q> + Ord,
    A: Clone,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.11.0.

Splits the collection into two at the value. Returns a new collection
with all elements greater than or equal to the value.

## Examples

Basic usage:

```rust
use std::collections::BTreeSet;

let mut a = BTreeSet::new();
a.insert(1);
a.insert(2);
a.insert(3);
a.insert(17);
a.insert(41);

let b = a.split_off(&3);

assert_eq!(a.len(), 2);
assert_eq!(b.len(), 3);

assert!(a.contains(&1));
assert!(a.contains(&2));

assert!(b.contains(&3));
assert!(b.contains(&17));
assert!(b.contains(&41));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1176).
