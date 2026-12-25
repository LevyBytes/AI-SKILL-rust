# `BTreeMap`: `upper_bound`

```rust
pub fn upper_bound<Q>(&self, bound: Bound<&Q>) -> Cursor<'_, K, V>
where
    K: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Nightly-only: `btree_cursors`.

Returns a [`Cursor`](../cursor-struct.md) pointing at the gap after the greatest key
smaller than the given bound.

Passing `Bound::Included(x)` will return a cursor pointing to the
gap after the greatest key smaller than or equal to `x`.

Passing `Bound::Excluded(x)` will return a cursor pointing to the
gap after the greatest key smaller than `x`.

Passing `Bound::Unbounded` will return a cursor pointing to the
gap after the greatest key in the map.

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

let cursor = map.upper_bound(Bound::Included(&3));
assert_eq!(cursor.peek_prev(), Some((&3, &"c")));
assert_eq!(cursor.peek_next(), Some((&4, &"d")));

let cursor = map.upper_bound(Bound::Excluded(&3));
assert_eq!(cursor.peek_prev(), Some((&2, &"b")));
assert_eq!(cursor.peek_next(), Some((&3, &"c")));

let cursor = map.upper_bound(Bound::Unbounded);
assert_eq!(cursor.peek_prev(), Some((&4, &"d")));
assert_eq!(cursor.peek_next(), None);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3023).
