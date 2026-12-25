# `Vec`: fallible shrinking with `try_shrink_to_fit` and `try_shrink_to`

## `try_shrink_to_fit`

```rust
pub fn try_shrink_to_fit(&mut self) -> Result<(), TryReserveError>
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `vec_fallible_shrink`.

Tries to shrink the capacity of the vector as much as possible

The behavior of this method depends on the allocator, which may either shrink the vector
in-place or reallocate. The resulting vector might still have some excess capacity, just as
is the case for [`with_capacity`](../construction/with-capacity-and-try-with-capacity.md#with_capacity). See [`Allocator::shrink`](../../../../core/alloc/allocator-trait/shrink.md) for more details.

### Errors

This function returns an error if the allocator fails to shrink the allocation,
the vector thereafter is still safe to use, the capacity remains unchanged
however. See [`Allocator::shrink`](../../../../core/alloc/allocator-trait/shrink.md).

### Examples

```rust
#![feature(vec_fallible_shrink)]

let mut vec = Vec::with_capacity(10);
vec.extend([1, 2, 3]);
assert!(vec.capacity() >= 10);
vec.try_shrink_to_fit().expect("for this test, shrink shouldn't fail");
assert!(vec.capacity() >= 3);
```

## `try_shrink_to`

```rust
pub fn try_shrink_to(&mut self, min_capacity: usize) -> Result<(), TryReserveError>
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `vec_fallible_shrink`.

Shrinks the capacity of the vector with a lower bound.

The capacity will remain at least as large as both the length
and the supplied value.

If the current capacity is less than the lower limit, this is a no-op.

### Errors

This function returns an error if the allocator fails to shrink the allocation,
the vector thereafter is still safe to use, the capacity remains unchanged
however. See [`Allocator::shrink`](../../../../core/alloc/allocator-trait/shrink.md).

### Examples

```rust
#![feature(vec_fallible_shrink)]

let mut vec = Vec::with_capacity(10);
vec.extend([1, 2, 3]);
assert!(vec.capacity() >= 10);
vec.try_shrink_to(4).expect("for this test, shrink shouldn't fail");
assert!(vec.capacity() >= 4);
vec.try_shrink_to(0).expect("this is a no-op and thus the allocator isn't involved.");
assert!(vec.capacity() >= 3);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1576).
