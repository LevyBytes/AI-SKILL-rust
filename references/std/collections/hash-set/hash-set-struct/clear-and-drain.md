# `HashSet`: `clear` and `drain`

## `drain`

```rust
pub fn drain(&mut self) -> Drain<'_, T, A>
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Stable since 1.6.0.

Clears the set, returning all elements as an iterator. Keeps the
allocated memory for reuse.

If the returned iterator is dropped before being fully consumed, it
drops the remaining elements. The returned iterator keeps a mutable
borrow on the set to optimize its implementation.

### Examples

```rust
use std::collections::HashSet;

let mut set = HashSet::from([1, 2, 3]);
assert!(!set.is_empty());

// print 1, 2, 3 in an arbitrary order
for i in set.drain() {
    println!("{i}");
}

assert!(set.is_empty());
```

## `clear`

```rust
pub fn clear(&mut self)
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Stable since 1.0.0.

Clears the set, removing all values.

### Examples

```rust
use std::collections::HashSet;

let mut v = HashSet::new();
v.insert(1);
v.clear();
assert!(v.is_empty());
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L453).
