# `HashSet`: `insert` and `replace`

## `insert`

```rust
pub fn insert(&mut self, value: T) -> bool
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Adds a value to the set.

Returns whether the value was newly inserted. That is:

- If the set did not previously contain this value, `true` is returned.
- If the set already contained this value, `false` is returned,
  and the set is not modified: original value is not replaced,
  and the value passed as argument is dropped.

### Examples

```rust
use std::collections::HashSet;

let mut set = HashSet::new();

assert_eq!(set.insert(2), true);
assert_eq!(set.insert(2), false);
assert_eq!(set.len(), 1);
```

## `replace`

```rust
pub fn replace(&mut self, value: T) -> Option<T>
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.9.0.

Adds a value to the set, replacing the existing value, if any, that is equal to the given
one. Returns the replaced value.

### Examples

```rust
use std::collections::HashSet;

let mut set = HashSet::new();
set.insert(Vec::<i32>::new());

assert_eq!(set.get(&[][..]).unwrap().capacity(), 0);
set.replace(Vec::with_capacity(10));
assert_eq!(set.get(&[][..]).unwrap().capacity(), 10);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1034).
