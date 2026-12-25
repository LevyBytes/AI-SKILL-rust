# `Arc`: cloning a borrowed value with `clone_from_ref`, `try_clone_from_ref`, `clone_from_ref_in` and `try_clone_from_ref_in`

## `clone_from_ref`

```rust
pub fn clone_from_ref(value: &T) -> Arc<T>
```

`impl<T: ?Sized + CloneToUninit> Arc<T>`. Nightly-only: `clone_from_ref`.

Constructs a new `Arc<T>` with a clone of `value`.

### Examples

```rust
#![feature(clone_from_ref)]
use std::sync::Arc;

let hello: Arc<str> = Arc::clone_from_ref("hello");
```

## `try_clone_from_ref`

```rust
pub fn try_clone_from_ref(value: &T) -> Result<Arc<T>, AllocError>
```

`impl<T: ?Sized + CloneToUninit> Arc<T>`. Nightly-only: `clone_from_ref`.

Constructs a new `Arc<T>` with a clone of `value`, returning an error if allocation fails

### Examples

```rust
#![feature(clone_from_ref)]
use std::sync::Arc;

let hello: Arc<str> = Arc::try_clone_from_ref("hello")?;
# Ok::<(), std::alloc::AllocError>(())
```

## `clone_from_ref_in`

```rust
pub fn clone_from_ref_in(value: &T, alloc: A) -> Arc<T, A>
```

`impl<T: ?Sized + CloneToUninit, A: Allocator> Arc<T, A>`. Nightly-only: `clone_from_ref`.

Constructs a new `Arc<T>` with a clone of `value` in the provided allocator.

### Examples

```rust
#![feature(clone_from_ref)]
#![feature(allocator_ext)]
use std::sync::Arc;
use std::alloc::System;

let hello: Arc<str, System> = Arc::clone_from_ref_in("hello", System);
```

## `try_clone_from_ref_in`

```rust
pub fn try_clone_from_ref_in(value: &T, alloc: A) -> Result<Arc<T, A>, AllocError>
```

`impl<T: ?Sized + CloneToUninit, A: Allocator> Arc<T, A>`. Nightly-only: `clone_from_ref`.

Constructs a new `Arc<T>` with a clone of `value` in the provided allocator, returning an error if allocation fails

### Examples

```rust
#![feature(clone_from_ref)]
#![feature(allocator_ext)]
use std::sync::Arc;
use std::alloc::System;

let hello: Arc<str, System> = Arc::try_clone_from_ref_in("hello", System)?;
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1522).
