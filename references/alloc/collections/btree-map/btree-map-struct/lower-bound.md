# `BTreeMap`: `lower_bound`

```rust
pub fn lower_bound<Q>(&self, bound: Bound<&Q>) -> Cursor<'_, K, V>
where
    K: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Nightly-only: `btree_cursors`.

Returns a [`Cursor`](../cursor-struct.md) pointing at the gap before the smallest key
greater than the given bound.

Passing `Bound::Included(x)` will return a cursor pointing to the
gap before the smallest key greater than or equal to `x`.

Passing `Bound::Excluded(x)` will return a cursor pointing to the
gap before the smallest key greater than `x`.

Passing `Bound::Unbounded` will return a cursor pointing to the
gap before the smallest key in the map.

## Examples

```rust
#![feature(btree_cursors)]

use std::collections::BTreeMap;
use std::ops::Bound;

let map = BTreeMap::from([
    (1, "a"),
    (2, "b"),
    (3, "c"),
    (4, "d"),
]);

let cursor = map.lower_bound(Bound::Included(&2));
assert_eq!(cursor.peek_prev(), Some((&1, &"a")));
assert_eq!(cursor.peek_next(), Some((&2, &"b")));

let cursor = map.lower_bound(Bound::Excluded(&2));
assert_eq!(cursor.peek_prev(), Some((&2, &"b")));
assert_eq!(cursor.peek_next(), Some((&3, &"c")));

let cursor = map.lower_bound(Bound::Unbounded);
assert_eq!(cursor.peek_prev(), None);
assert_eq!(cursor.peek_next(), Some((&1, &"a")));
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L2900).
