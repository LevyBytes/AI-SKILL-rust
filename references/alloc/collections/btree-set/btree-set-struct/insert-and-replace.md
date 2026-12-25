# `BTreeSet`: adding an element with `insert` and `replace`

## `insert`

```rust
pub fn insert(&mut self, value: T) -> bool
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Adds a value to the set.

Returns whether the value was newly inserted. That is:

- If the set did not previously contain an equal value, `true` is
  returned.
- If the set already contained an equal value, `false` is returned, and
  the entry is not updated.

See the [module-level documentation](btree-set-struct.md) for more.

### Examples

```rust
use std::collections::BTreeSet;

let mut set = BTreeSet::new();

assert_eq!(set.insert(2), true);
assert_eq!(set.insert(2), false);
assert_eq!(set.len(), 1);
```

## `replace`

```rust
pub fn replace(&mut self, value: T) -> Option<T>
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.9.0.

Adds a value to the set, replacing the existing element, if any, that is
equal to the value. Returns the replaced element.

### Examples

```rust
use std::collections::BTreeSet;

let mut set = BTreeSet::new();
set.insert(Vec::<i32>::new());

assert_eq!(set.get(&[][..]).unwrap().capacity(), 0);
set.replace(Vec::with_capacity(10));
assert_eq!(set.get(&[][..]).unwrap().capacity(), 10);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L899).
