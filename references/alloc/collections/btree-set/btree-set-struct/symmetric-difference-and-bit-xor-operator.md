# `BTreeSet`: elements of exactly one set with `symmetric_difference` and the `^` operator

## `symmetric_difference`

```rust
pub fn symmetric_difference<'a>(
    &'a self,
    other: &'a BTreeSet<T, A>,
) -> SymmetricDifference<'a, T>
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Visits the elements representing the symmetric difference,
i.e., the elements that are in `self` or in `other` but not in both,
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

let sym_diff: Vec<_> = a.symmetric_difference(&b).cloned().collect();
assert_eq!(sym_diff, [1, 3]);
```

## `BitXor<&BTreeSet<T, A>>` for `&BTreeSet<T, A>`

```rust
impl<T: Ord + Clone, A: AllocatorClone> BitXor<&BTreeSet<T, A>> for &BTreeSet<T, A> {
    fn bitxor(self, rhs: &BTreeSet<T, A>) -> BTreeSet<T, A>;
}
```

Stable since 1.0.0.

Returns the symmetric difference of `self` and `rhs` as a new `BTreeSet<T>`.

### Examples

```rust
use std::collections::BTreeSet;

let a = BTreeSet::from([1, 2, 3]);
let b = BTreeSet::from([2, 3, 4]);

let result = &a ^ &b;
assert_eq!(result, BTreeSet::from([1, 4]));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L484).
