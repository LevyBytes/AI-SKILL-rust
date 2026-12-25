# `Box`: using a custom allocator with `new_in`, `try_new_in` and `allocator`

## `new_in`

```rust
#[must_use]
pub fn new_in(x: T, alloc: A) -> Self
```

`impl<T, A: Allocator> Box<T, A>`. Stable since 1.100.0.

Allocates memory in the given allocator then places `x` into it.

This doesn't actually allocate if `T` is zero-sized.
See the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section for more details.

### Examples

```rust
use std::alloc::System;

let five = Box::new_in(5, System);
```

## `try_new_in`

```rust
pub fn try_new_in(x: T, alloc: A) -> Result<Self, AllocError>
```

`impl<T, A: Allocator> Box<T, A>`. Nightly-only: `allocator_ext`.

Allocates memory in the given allocator then places `x` into it,
returning an error if the allocation fails

This doesn't actually allocate if `T` is zero-sized.
See the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section for more details.

### Examples

```rust
#![feature(allocator_ext)]

use std::alloc::System;

let five = Box::try_new_in(5, System)?;
# Ok::<(), std::alloc::AllocError>(())
```

## `allocator`

```rust
pub fn allocator(b: &Self) -> &A
```

`impl<T: ?Sized, A: Allocator> Box<T, A>`. Stable since 1.100.0.

Returns a reference to the underlying allocator.

Note: this is an associated function, which means that you have
to call it as `Box::allocator(&b)` instead of `b.allocator()`. This
is so that there is no conflict with a method on the inner type.

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L465).
