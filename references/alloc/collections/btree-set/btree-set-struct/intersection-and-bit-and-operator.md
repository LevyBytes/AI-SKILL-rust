# `BTreeSet`: common elements with `intersection` and the `&` operator

## `intersection`

```rust
pub fn intersection<'a>(&'a self, other: &'a BTreeSet<T, A>) -> Intersection<'a, T, A>
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Visits the elements representing the intersection,
i.e., the elements that are both in `self` and `other`,
in ascending order.

### Examples

```rust
use std::collections::BTreeSet;

let mut a = BTreeSet::new();
a.insert(1);
a.insert(2);

let mut b = BTreeSet::new();
b.insert(2);
b.insert(3);

let intersection: Vec<_> = a.intersection(&b).cloned().collect();
assert_eq!(intersection, [2]);
```

## `BitAnd<&BTreeSet<T, A>>` for `&BTreeSet<T, A>`

```rust
impl<T: Ord + Clone, A: AllocatorClone> BitAnd<&BTreeSet<T, A>> for &BTreeSet<T, A> {
    fn bitand(self, rhs: &BTreeSet<T, A>) -> BTreeSet<T, A>;
}
```

Stable since 1.0.0.

Returns the intersection of `self` and `rhs` as a new `BTreeSet<T>`.

### Examples

```rust
use std::collections::BTreeSet;

let a = BTreeSet::from([1, 2, 3]);
let b = BTreeSet::from([2, 3, 4]);

let result = &a & &b;
assert_eq!(result, BTreeSet::from([2, 3]));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L515).
