# `BTreeSet`: `upper_bound`

```rust
pub fn upper_bound<Q>(&self, bound: Bound<&Q>) -> Cursor<'_, T>
where
    T: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Nightly-only: `btree_cursors`.

Returns a [`Cursor`](../cursor-struct.md) pointing at the gap after the greatest element
smaller than the given bound.

Passing `Bound::Included(x)` will return a cursor pointing to the
gap after the greatest element smaller than or equal to `x`.

Passing `Bound::Excluded(x)` will return a cursor pointing to the
gap after the greatest element smaller than `x`.

Passing `Bound::Unbounded` will return a cursor pointing to the
gap after the greatest element in the set.

## Examples

```rust
#![feature(btree_cursors)]

use std::collections::BTreeSet;
use std::ops::Bound;

let set = BTreeSet::from([1, 2, 3, 4]);

let cursor = set.upper_bound(Bound::Included(&3));
assert_eq!(cursor.peek_prev(), Some(&3));
assert_eq!(cursor.peek_next(), Some(&4));

let cursor = set.upper_bound(Bound::Excluded(&3));
assert_eq!(cursor.peek_prev(), Some(&2));
assert_eq!(cursor.peek_next(), Some(&3));

let cursor = set.upper_bound(Bound::Unbounded);
assert_eq!(cursor.peek_prev(), Some(&4));
assert_eq!(cursor.peek_next(), None);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1416).
