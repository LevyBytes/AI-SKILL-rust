# `Vec`: preallocating in a custom allocator with `with_capacity_in` and `try_with_capacity_in`

## `with_capacity_in`

```rust
pub fn with_capacity_in(capacity: usize, alloc: A) -> Self
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.100.0; const is nightly-only: `const_heap`.

Constructs a new, empty `Vec<T, A>` with at least the specified capacity
with the provided allocator.

The vector will be able to hold at least `capacity` elements without
reallocating. This method is allowed to allocate for more elements than
`capacity`. If `capacity` is zero, the vector [will not allocate](../../vec-module.md#memory-layout).

It is important to note that although the returned vector has the
minimum *capacity* specified, the vector will have a zero *length*. For
an explanation of the difference between length and capacity, see
*[Capacity and reallocation](../capacity/capacity-and-reallocation.md#capacity-and-reallocation)*.

If it is important to know the exact allocated capacity of a `Vec`,
always use the [`capacity`](../capacity/capacity.md) method after construction.

For `Vec<T, A>` where `T` is a zero-sized type, the vector
[will not allocate](../../vec-module.md#memory-layout), and the capacity will always be `usize::MAX`.

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
use std::alloc::System;

let mut vec = Vec::with_capacity_in(10, System);

// The vector contains no items, even though it has capacity for more
assert_eq!(vec.len(), 0);
assert!(vec.capacity() >= 10);

// These are all done without reallocating...
for i in 0..10 {
    vec.push(i);
}
assert_eq!(vec.len(), 10);
assert!(vec.capacity() >= 10);

// ...but this may make the vector reallocate
vec.push(11);
assert_eq!(vec.len(), 11);
assert!(vec.capacity() >= 11);

// A vector of a zero-sized type will always over-allocate, since no
// allocation is necessary
let vec_units = Vec::<(), System>::with_capacity_in(10, System);
assert_eq!(vec_units.capacity(), usize::MAX);
```

## `try_with_capacity_in`

```rust
pub fn try_with_capacity_in(capacity: usize, alloc: A) -> Result<Self, TryReserveError>
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new, empty `Vec<T, A>` with at least the specified capacity
with the provided allocator.

The vector will be able to hold at least `capacity` elements without
reallocating. This method is allowed to allocate for more elements than
`capacity`. If `capacity` is zero, the vector [will not allocate](../../vec-module.md#memory-layout).

### Errors

Returns an error if the capacity exceeds `isize::MAX` _bytes_,
or if the allocator reports allocation failure.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L935).
