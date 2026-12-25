# `BTreeMap`: `merge`

```rust
pub fn merge(&mut self, other: Self, conflict: impl FnMut(&K, V, V) -> V)
where
    K: Ord,
    A: Clone,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Nightly-only: `btree_merge`.

Moves all elements from `other` into `self`, leaving `other` empty.

If a key from `other` is already present in `self`, then the `conflict`
closure is used to return a value to `self`. The `conflict`
closure takes in a borrow of `self`'s key, `self`'s value, and `other`'s value
in that order.

An example of why one might use this method over [`append`](append.md)
is to combine `self`'s value with `other`'s value when their keys conflict.

Similar to [`insert`](insert-and-try-insert.md#insert), though, the key is not overwritten,
which matters for types that can be `==` without being identical.

## Examples

```rust
#![feature(btree_merge)]
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
a.insert(1, String::from("a"));
a.insert(2, String::from("b"));
a.insert(3, String::from("c")); // Note: Key (3) also present in b.

let mut b = BTreeMap::new();
b.insert(3, String::from("d")); // Note: Key (3) also present in a.
b.insert(4, String::from("e"));
b.insert(5, String::from("f"));

// concatenate a's value and b's value
a.merge(b, |_, a_val, b_val| {
    format!("{a_val}{b_val}")
});

assert_eq!(a.len(), 5); // all of b's keys in a

assert_eq!(a[&1], "a");
assert_eq!(a[&2], "b");
assert_eq!(a[&3], "cd"); // Note: "c" has been combined with "d".
assert_eq!(a[&4], "e");
assert_eq!(a[&5], "f");
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L1292).
