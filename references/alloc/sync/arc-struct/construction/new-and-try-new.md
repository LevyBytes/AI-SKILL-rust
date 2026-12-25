# `Arc`: allocating a value with `new` and `try_new`

## `new`

```rust
pub fn new(data: T) -> Arc<T>
```

`impl<T> Arc<T>`. Stable since 1.0.0.

Constructs a new `Arc<T>`.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);
```

## `try_new`

```rust
pub fn try_new(data: T) -> Result<Arc<T>, AllocError>
```

`impl<T> Arc<T>`. Nightly-only: `allocator_ext`.

Constructs a new `Arc<T>`, returning an error if allocation fails.

### Examples

```rust
#![feature(allocator_ext)]
use std::sync::Arc;

let five = Arc::try_new(5)?;
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L444).
