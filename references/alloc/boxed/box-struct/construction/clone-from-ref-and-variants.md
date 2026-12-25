# `Box`: cloning a borrowed value with `clone_from_ref`, `try_clone_from_ref`, `clone_from_ref_in` and `try_clone_from_ref_in`

## `clone_from_ref`

```rust
#[must_use]
pub fn clone_from_ref(src: &T) -> Box<T>
```

`impl<T: ?Sized + CloneToUninit> Box<T>`. Nightly-only: `clone_from_ref`.

Allocates memory on the heap then clones `src` into it.

This doesn't actually allocate if `src` is zero-sized.
See the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section for more details.

### Examples

```rust
#![feature(clone_from_ref)]

let hello: Box<str> = Box::clone_from_ref("hello");
```

## `try_clone_from_ref`

```rust
pub fn try_clone_from_ref(src: &T) -> Result<Box<T>, AllocError>
```

`impl<T: ?Sized + CloneToUninit> Box<T>`. Nightly-only: `clone_from_ref`.

Allocates memory on the heap then clones `src` into it, returning an error if allocation fails.

This doesn't actually allocate if `src` is zero-sized.
See the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section for more details.

### Examples

```rust
#![feature(clone_from_ref)]

let hello: Box<str> = Box::try_clone_from_ref("hello")?;
# Ok::<(), std::alloc::AllocError>(())
```

## `clone_from_ref_in`

```rust
#[must_use]
pub fn clone_from_ref_in(src: &T, alloc: A) -> Box<T, A>
```

`impl<T: ?Sized + CloneToUninit, A: Allocator> Box<T, A>`. Nightly-only: `clone_from_ref`.

Allocates memory in the given allocator then clones `src` into it.

This doesn't actually allocate if `src` is zero-sized.
See the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section for more details.

### Examples

```rust
#![feature(clone_from_ref)]

use std::alloc::System;

let hello: Box<str, System> = Box::clone_from_ref_in("hello", System);
```

## `try_clone_from_ref_in`

```rust
pub fn try_clone_from_ref_in(src: &T, alloc: A) -> Result<Box<T, A>, AllocError>
```

`impl<T: ?Sized + CloneToUninit, A: Allocator> Box<T, A>`. Nightly-only: `clone_from_ref`.

Allocates memory in the given allocator then clones `src` into it, returning an error if allocation fails.

This doesn't actually allocate if `src` is zero-sized.
See the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section for more details.

### Examples

```rust
#![feature(clone_from_ref)]

use std::alloc::System;

let hello: Box<str, System> = Box::try_clone_from_ref_in("hello", System)?;
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L811).
