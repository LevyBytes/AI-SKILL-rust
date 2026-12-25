# `BTreeSet`: counting elements with `len` and `is_empty`

## `len`

```rust
#[must_use]
pub fn len(&self) -> usize
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0; const is nightly-only: `const_btree_len`.

Returns the number of elements in the set.

### Examples

```rust
use std::collections::BTreeSet;

let mut v = BTreeSet::new();
assert_eq!(v.len(), 0);
v.insert(1);
assert_eq!(v.len(), 1);
```

## `is_empty`

```rust
#[must_use]
pub fn is_empty(&self) -> bool
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0; const is nightly-only: `const_btree_len`.

Returns `true` if the set contains no elements.

### Examples

```rust
use std::collections::BTreeSet;

let mut v = BTreeSet::new();
assert!(v.is_empty());
v.insert(1);
assert!(!v.is_empty());
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1268).
