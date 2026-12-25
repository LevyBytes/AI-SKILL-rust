# `BTreeSet`: `range`

```rust
pub fn range<K, R>(&self, range: R) -> Range<'_, T>
where
    K: Ord + ?Sized,
    T: Borrow<K> + Ord,
    R: RangeBounds<K>,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.17.0.

Constructs a double-ended iterator over a sub-range of elements in the set.
The simplest way is to use the range syntax `min..max`, thus `range(min..max)` will
yield elements from min (inclusive) to max (exclusive).
The range may also be entered as `(Bound<T>, Bound<T>)`, so for example
`range((Excluded(4), Included(10)))` will yield a left-exclusive, right-inclusive
range from 4 to 10.

## Panics

Panics if range `start > end`.
Panics if range `start == end` and both bounds are `Excluded`.

## Examples

```rust
use std::collections::BTreeSet;
use std::ops::Bound::Included;

let mut set = BTreeSet::new();
set.insert(3);
set.insert(5);
set.insert(8);
for &elem in set.range((Included(&4), Included(&8))) {
    println!("{elem}");
}
assert_eq!(Some(&5), set.range(4..).next());
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L397).
