# `BTreeSet`: iterating in ascending order with `iter` and `IntoIterator`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, T>
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Gets an iterator that visits the elements in the `BTreeSet` in ascending
order.

### Examples

```rust
use std::collections::BTreeSet;

let set = BTreeSet::from([3, 1, 2]);
let mut set_iter = set.iter();
assert_eq!(set_iter.next(), Some(&1));
assert_eq!(set_iter.next(), Some(&2));
assert_eq!(set_iter.next(), Some(&3));
assert_eq!(set_iter.next(), None);
```

## `IntoIterator` for `BTreeSet<T, A>`

```rust
impl<T, A: AllocatorClone> IntoIterator for BTreeSet<T, A> {
    fn into_iter(self) -> IntoIter<T, A>;
}
```

Stable since 1.0.0.

Gets an iterator for moving out the `BTreeSet`'s contents in ascending order.

### Examples

```rust
use std::collections::BTreeSet;

let set = BTreeSet::from([1, 2, 3, 4]);

let v: Vec<_> = set.into_iter().collect();
assert_eq!(v, [1, 2, 3, 4]);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1244).
