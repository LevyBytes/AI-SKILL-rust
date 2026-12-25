# `BTreeSet`: `contains`

```rust
pub fn contains<Q>(&self, value: &Q) -> bool
where
    T: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Returns `true` if the set contains an element equal to the value.

[Lookup by a borrowed form of the value, whose ordering must match](get.md).

## Examples

```rust
use std::collections::BTreeSet;

let set = BTreeSet::from([1, 2, 3]);
assert_eq!(set.contains(&1), true);
assert_eq!(set.contains(&4), false);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L605).
