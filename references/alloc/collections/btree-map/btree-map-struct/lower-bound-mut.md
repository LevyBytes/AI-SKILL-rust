# `BTreeMap`: `lower_bound_mut`

```rust
pub fn lower_bound_mut<Q>(&mut self, bound: Bound<&Q>) -> CursorMut<'_, K, V, A>
where
    K: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Nightly-only: `btree_cursors`.

Returns a [`CursorMut`](../cursor-mut-struct/cursor-mut-struct.md) pointing at the gap before the smallest key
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

let mut map = BTreeMap::from([
    (1, "a"),
    (2, "b"),
    (3, "c"),
    (4, "d"),
]);

let mut cursor = map.lower_bound_mut(Bound::Included(&2));
assert_eq!(cursor.peek_prev(), Some((&1, &mut "a")));
assert_eq!(cursor.peek_next(), Some((&2, &mut "b")));

let mut cursor = map.lower_bound_mut(Bound::Excluded(&2));
assert_eq!(cursor.peek_prev(), Some((&2, &mut "b")));
assert_eq!(cursor.peek_next(), Some((&3, &mut "c")));

let mut cursor = map.lower_bound_mut(Bound::Unbounded);
assert_eq!(cursor.peek_prev(), None);
assert_eq!(cursor.peek_next(), Some((&1, &mut "a")));
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L2953).
