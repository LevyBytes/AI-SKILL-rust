# `HashSet`: `new` and `with_capacity`

## `new`

```rust
#[must_use]
pub fn new() -> HashSet<T, RandomState>
```

`impl<T> HashSet<T, RandomState>`. Stable since 1.0.0.

Creates an empty `HashSet`.

The hash set is initially created with a capacity of 0, so it will not allocate until it
is first inserted into.

### Examples

```rust
use std::collections::HashSet;
let set: HashSet<i32> = HashSet::new();
```

## `with_capacity`

```rust
#[must_use]
pub fn with_capacity(capacity: usize) -> HashSet<T, RandomState>
```

`impl<T> HashSet<T, RandomState>`. Stable since 1.0.0.

Creates an empty `HashSet` with at least the specified capacity.

The hash set will be able to hold at least `capacity` elements without
reallocating. This method is allowed to allocate for more elements than
`capacity`. If `capacity` is zero, the hash set will not allocate.

### Examples

```rust
use std::collections::HashSet;
let set: HashSet<i32> = HashSet::with_capacity(10);
assert!(set.capacity() >= 10);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L149).
