# `Vec`: taking a vector apart with `into_raw_parts_with_allocator` and `into_parts_with_allocator`

## `into_raw_parts_with_allocator`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_raw_parts_with_allocator(self) -> (*mut T, usize, usize, A)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.100.0; const is nightly-only: `const_heap`.

Decomposes a `Vec<T>` into its raw components: `(pointer, length, capacity, allocator)`.

Returns the raw pointer to the underlying data, the length of the vector (in elements),
the allocated capacity of the data (in elements), and the allocator. These are the same
arguments in the same order as the arguments to [`from_raw_parts_in`](from-raw-parts-in.md).

After calling this function, the caller is responsible for the
memory previously managed by the `Vec`. The only way to do
this is to convert the raw pointer, length, and capacity back
into a `Vec` with the [`from_raw_parts_in`](from-raw-parts-in.md) function, allowing
the destructor to perform the cleanup.

### Examples

```rust
use std::alloc::System;

let mut v: Vec<i32, System> = Vec::new_in(System);
v.push(-1);
v.push(0);
v.push(1);

let (ptr, len, cap, alloc) = v.into_raw_parts_with_allocator();

let rebuilt = unsafe {
    // We can now make changes to the components, such as
    // transmuting the raw pointer to a compatible type.
    let ptr = ptr as *mut u32;

    Vec::from_raw_parts_in(ptr, len, cap, alloc)
};
assert_eq!(rebuilt, [4294967295, 0, 1]);
```

## `into_parts_with_allocator`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_parts_with_allocator(self) -> (NonNull<T>, usize, usize, A)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.100.0; const is nightly-only: `const_heap`.

Decomposes a `Vec<T>` into its raw components: `(NonNull pointer, length, capacity, allocator)`.

Returns the `NonNull` pointer to the underlying data, the length of the vector (in elements),
the allocated capacity of the data (in elements), and the allocator. These are the same
arguments in the same order as the arguments to [`from_parts_in`](from-parts-in.md).

After calling this function, the caller is responsible for the
memory previously managed by the `Vec`. The only way to do
this is to convert the `NonNull` pointer, length, and capacity back
into a `Vec` with the [`from_parts_in`](from-parts-in.md) function, allowing
the destructor to perform the cleanup.

### Examples

```rust
use std::alloc::System;

let mut v: Vec<i32, System> = Vec::new_in(System);
v.push(-1);
v.push(0);
v.push(1);

let (ptr, len, cap, alloc) = v.into_parts_with_allocator();

let rebuilt = unsafe {
    // We can now make changes to the components, such as
    // transmuting the raw pointer to a compatible type.
    let ptr = ptr.cast::<u32>();

    Vec::from_parts_in(ptr, len, cap, alloc)
};
assert_eq!(rebuilt, [4294967295, 0, 1]);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1275).
