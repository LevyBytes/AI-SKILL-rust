# `HashSet`: `iter` and `IntoIterator`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, T>
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Stable since 1.0.0.

An iterator visiting all elements in arbitrary order.
The iterator element type is `&'a T`.

### Examples

```rust
use std::collections::HashSet;
let mut set = HashSet::new();
set.insert("a");
set.insert("b");

// Will print in an arbitrary order.
for x in set.iter() {
    println!("{x}");
}
```

### Performance

In the current implementation, iterating over set takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

## `IntoIterator` for `HashSet<T, S, A>`

```rust
impl<T, S, A: Allocator> IntoIterator for HashSet<T, S, A> {
    fn into_iter(self) -> IntoIter<T, A>;
}
```

Stable since 1.0.0.

Creates a consuming iterator, that is, one that moves each value out
of the set in arbitrary order. The set cannot be used after calling
this.

### Examples

```rust
use std::collections::HashSet;
let mut set = HashSet::new();
set.insert("a".to_string());
set.insert("b".to_string());

// Not possible to collect to a Vec<String> with a regular `.iter()`.
let v: Vec<String> = set.into_iter().collect();

// Will print in an arbitrary order.
for x in &v {
    println!("{x}");
}
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L388).
