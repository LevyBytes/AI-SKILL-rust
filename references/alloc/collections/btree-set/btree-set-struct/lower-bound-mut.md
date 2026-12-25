# `BTreeSet`: `lower_bound_mut`

```rust
pub fn lower_bound_mut<Q>(&mut self, bound: Bound<&Q>) -> CursorMut<'_, T, A>
where
    T: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Nightly-only: `btree_cursors`.

Returns a [`CursorMut`](../cursor-mut-struct/cursor-mut-struct.md) pointing at the gap before the smallest element
greater than the given bound.

Passing `Bound::Included(x)` will return a cursor pointing to the
gap before the smallest element greater than or equal to `x`.

Passing `Bound::Excluded(x)` will return a cursor pointing to the
gap before the smallest element greater than `x`.

Passing `Bound::Unbounded` will return a cursor pointing to the
gap before the smallest element in the set.

## Examples

```rust
#![feature(btree_cursors)]

use std::collections::BTreeSet;
use std::ops::Bound;

let mut set = BTreeSet::from([1, 2, 3, 4]);

let mut cursor = set.lower_bound_mut(Bound::Included(&2));
assert_eq!(cursor.peek_prev(), Some(&1));
assert_eq!(cursor.peek_next(), Some(&2));

let mut cursor = set.lower_bound_mut(Bound::Excluded(&2));
assert_eq!(cursor.peek_prev(), Some(&2));
assert_eq!(cursor.peek_next(), Some(&3));

let mut cursor = set.lower_bound_mut(Bound::Unbounded);
assert_eq!(cursor.peek_prev(), None);
assert_eq!(cursor.peek_next(), Some(&1));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1373).
