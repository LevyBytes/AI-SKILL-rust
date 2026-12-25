# `BTreeSet`: elements of one set only with `difference` and the `-` operator

## `difference`

```rust
pub fn difference<'a>(&'a self, other: &'a BTreeSet<T, A>) -> Difference<'a, T, A>
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Visits the elements representing the difference,
i.e., the elements that are in `self` but not in `other`,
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

let diff: Vec<_> = a.difference(&b).cloned().collect();
assert_eq!(diff, [1]);
```

## `Sub<&BTreeSet<T, A>>` for `&BTreeSet<T, A>`

```rust
impl<T: Ord + Clone, A: AllocatorClone> Sub<&BTreeSet<T, A>> for &BTreeSet<T, A> {
    fn sub(self, rhs: &BTreeSet<T, A>) -> BTreeSet<T, A>;
}
```

Stable since 1.0.0.

Returns the difference of `self` and `rhs` as a new `BTreeSet<T>`.

### Examples

```rust
use std::collections::BTreeSet;

let a = BTreeSet::from([1, 2, 3]);
let b = BTreeSet::from([3, 4, 5]);

let result = &a - &b;
assert_eq!(result, BTreeSet::from([1, 2]));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L427).
