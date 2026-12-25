# `HashMap`: `new_in` and `with_capacity_in`

## `new_in`

```rust
#[must_use]
pub fn new_in(alloc: A) -> Self
```

`impl<K, V, A: Allocator> HashMap<K, V, RandomState, A>`. Nightly-only: `allocator_ext`.

Creates an empty `HashMap` using the given allocator.

The hash map is initially created with a capacity of 0, so it will not allocate until it
is first inserted into.

### Examples

```rust
# #![feature(allocator_ext)]
use std::collections::HashMap;
use std::alloc::Global;

let map: HashMap<i32, i32> = HashMap::new_in(Global);
```

## `with_capacity_in`

```rust
#[must_use]
pub fn with_capacity_in(capacity: usize, alloc: A) -> Self
```

`impl<K, V, A: Allocator> HashMap<K, V, RandomState, A>`. Nightly-only: `allocator_ext`.

Creates an empty `HashMap` with at least the specified capacity using
the given allocator.

[How `capacity` relates to the space the hash map allocates](new-and-with-capacity.md#with_capacity).

### Examples

```rust
# #![feature(allocator_ext)]
use std::collections::HashMap;
use std::alloc::Global;

let map: HashMap<i32, i32> = HashMap::with_capacity_in(10, Global);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L311).
