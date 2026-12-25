# `HashSet`: `new_in` and `with_capacity_in`

## `new_in`

```rust
#[must_use]
pub fn new_in(alloc: A) -> HashSet<T, RandomState, A>
```

`impl<T, A: Allocator> HashSet<T, RandomState, A>`. Nightly-only: `allocator_ext`.

Creates an empty `HashSet` in the provided allocator.

The hash set is initially created with a capacity of 0, so it will not allocate until it
is first inserted into.

### Examples

```rust
# #![feature(allocator_ext)]
use std::alloc::Global;
use std::collections::HashSet;

let set: HashSet<i32> = HashSet::new_in(Global);
```

## `with_capacity_in`

```rust
#[must_use]
pub fn with_capacity_in(capacity: usize, alloc: A) -> HashSet<T, RandomState, A>
```

`impl<T, A: Allocator> HashSet<T, RandomState, A>`. Nightly-only: `allocator_ext`.

Creates an empty `HashSet` with at least the specified capacity.

[How `capacity` relates to the space the hash set allocates](new-and-with-capacity.md#with_capacity).

### Examples

```rust
# #![feature(allocator_ext)]
use std::collections::HashSet;
use std::alloc::Global;

let set: HashSet<i32> = HashSet::with_capacity_in(10, Global);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L191).
