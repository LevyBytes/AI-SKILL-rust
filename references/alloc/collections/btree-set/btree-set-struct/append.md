# `BTreeSet`: `append`

```rust
pub fn append(&mut self, other: &mut Self)
where
    T: Ord,
    A: Clone,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.11.0.

Moves all elements from `other` into `self`, leaving `other` empty.

## Examples

```rust
use std::collections::BTreeSet;

let mut a = BTreeSet::new();
a.insert(1);
a.insert(2);
a.insert(3);

let mut b = BTreeSet::new();
b.insert(3);
b.insert(4);
b.insert(5);

a.append(&mut b);

assert_eq!(a.len(), 5);
assert_eq!(b.len(), 0);

assert!(a.contains(&1));
assert!(a.contains(&2));
assert!(a.contains(&3));
assert!(a.contains(&4));
assert!(a.contains(&5));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1138).
