# `HashSet`: `get_or_insert` and `get_or_insert_with`

## `get_or_insert`

```rust
pub fn get_or_insert(&mut self, value: T) -> &T
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Nightly-only: `hash_set_entry`.

Inserts the given `value` into the set if it is not present, then
returns a reference to the value in the set.

### Examples

```rust
#![feature(hash_set_entry)]

use std::collections::HashSet;

let mut set = HashSet::from([1, 2, 3]);
assert_eq!(set.len(), 3);
assert_eq!(set.get_or_insert(2), &2);
assert_eq!(set.get_or_insert(100), &100);
assert_eq!(set.len(), 4); // 100 was inserted
```

## `get_or_insert_with`

```rust
pub fn get_or_insert_with<Q, F>(&mut self, value: &Q, f: F) -> &T
where
    T: Borrow<Q>,
    Q: Hash + Eq + ?Sized,
    F: FnOnce(&Q) -> T,
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Nightly-only: `hash_set_entry`.

Inserts a value computed from `f` into the set if the given `value` is
not present, then returns a reference to the value in the set.

### Examples

```rust
#![feature(hash_set_entry)]

use std::collections::HashSet;

let mut set: HashSet<String> = ["cat", "dog", "horse"]
    .iter().map(|&pet| pet.to_owned()).collect();

assert_eq!(set.len(), 3);
for &pet in &["cat", "dog", "fish"] {
    let value = set.get_or_insert_with(pet, str::to_owned);
    assert_eq!(value, pet);
}
assert_eq!(set.len(), 4); // a new "fish" was inserted
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L857).
