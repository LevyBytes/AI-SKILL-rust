# `BTreeSet`: all elements of two sets with `union` and the `|` operator

## `union`

```rust
pub fn union<'a>(&'a self, other: &'a BTreeSet<T, A>) -> Union<'a, T>
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Visits the elements representing the union,
i.e., all the elements in `self` or `other`, without duplicates,
in ascending order.

### Examples

```rust
use std::collections::BTreeSet;

let mut a = BTreeSet::new();
a.insert(1);

let mut b = BTreeSet::new();
b.insert(2);

let union: Vec<_> = a.union(&b).cloned().collect();
assert_eq!(union, [1, 2]);
```

## `BitOr<&BTreeSet<T, A>>` for `&BTreeSet<T, A>`

```rust
impl<T: Ord + Clone, A: AllocatorClone> BitOr<&BTreeSet<T, A>> for &BTreeSet<T, A> {
    fn bitor(self, rhs: &BTreeSet<T, A>) -> BTreeSet<T, A>;
}
```

Stable since 1.0.0.

Returns the union of `self` and `rhs` as a new `BTreeSet<T>`.

### Examples

```rust
use std::collections::BTreeSet;

let a = BTreeSet::from([1, 2, 3]);
let b = BTreeSet::from([3, 4, 5]);

let result = &a | &b;
assert_eq!(result, BTreeSet::from([1, 2, 3, 4, 5]));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L562).
