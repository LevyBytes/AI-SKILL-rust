# `BTreeSet`: `upper_bound_mut`

```rust
pub fn upper_bound_mut<Q>(&mut self, bound: Bound<&Q>) -> CursorMut<'_, T, A>
where
    T: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Nightly-only: `btree_cursors`.

Returns a [`CursorMut`](../cursor-mut-struct/cursor-mut-struct.md) pointing at the gap after the greatest element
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

let mut set = BTreeSet::from([1, 2, 3, 4]);

let mut cursor = set.upper_bound_mut(Bound::Included(&3));
assert_eq!(cursor.peek_prev(), Some(&3));
assert_eq!(cursor.peek_next(), Some(&4));

let mut cursor = set.upper_bound_mut(Bound::Excluded(&3));
assert_eq!(cursor.peek_prev(), Some(&2));
assert_eq!(cursor.peek_next(), Some(&3));

let mut cursor = set.upper_bound_mut(Bound::Unbounded);
assert_eq!(cursor.peek_prev(), Some(&4));
assert_eq!(cursor.peek_next(), None);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1459).
