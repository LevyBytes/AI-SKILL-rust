# `Arc`: using a custom allocator with `new_in`, `try_new_in` and `allocator`

## `new_in`

```rust
pub fn new_in(data: T, alloc: A) -> Arc<T, A>
```

`impl<T, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Arc<T>` in the provided allocator.

### Examples

```rust
#![feature(allocator_ext)]

use std::sync::Arc;
use std::alloc::System;

let five = Arc::new_in(5, System);
```

## `try_new_in`

```rust
pub fn try_new_in(data: T, alloc: A) -> Result<Arc<T, A>, AllocError>
```

`impl<T, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Arc<T, A>` in the provided allocator, returning an error if allocation fails.

### Examples

```rust
#![feature(allocator_ext)]

use std::sync::Arc;
use std::alloc::System;

let five = Arc::try_new_in(5, System)?;
# Ok::<(), std::alloc::AllocError>(())
```

## `allocator`

```rust
pub fn allocator(this: &Self) -> &A
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

Note: this is an associated function, which means that you have
to call it as `Arc::allocator(&a)` instead of `a.allocator()`. This
is so that there is no conflict with a method on the inner type.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L706).
