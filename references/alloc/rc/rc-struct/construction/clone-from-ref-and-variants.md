# `Rc`: cloning a borrowed value with `clone_from_ref`, `try_clone_from_ref`, `clone_from_ref_in` and `try_clone_from_ref_in`

## `clone_from_ref`

```rust
pub fn clone_from_ref(value: &T) -> Rc<T>
```

`impl<T: ?Sized + CloneToUninit> Rc<T>`. Nightly-only: `clone_from_ref`.

Constructs a new `Rc<T>` with a clone of `value`.

### Examples

```rust
#![feature(clone_from_ref)]
use std::rc::Rc;

let hello: Rc<str> = Rc::clone_from_ref("hello");
```

## `try_clone_from_ref`

```rust
pub fn try_clone_from_ref(value: &T) -> Result<Rc<T>, AllocError>
```

`impl<T: ?Sized + CloneToUninit> Rc<T>`. Nightly-only: `clone_from_ref`.

Constructs a new `Rc<T>` with a clone of `value`, returning an error if allocation fails

### Examples

```rust
#![feature(clone_from_ref)]
use std::rc::Rc;

let hello: Rc<str> = Rc::try_clone_from_ref("hello")?;
# Ok::<(), std::alloc::AllocError>(())
```

## `clone_from_ref_in`

```rust
pub fn clone_from_ref_in(value: &T, alloc: A) -> Rc<T, A>
```

`impl<T: ?Sized + CloneToUninit, A: Allocator> Rc<T, A>`. Nightly-only: `clone_from_ref`.

Constructs a new `Rc<T>` with a clone of `value` in the provided allocator.

### Examples

```rust
#![feature(clone_from_ref)]
#![feature(allocator_ext)]
use std::rc::Rc;
use std::alloc::System;

let hello: Rc<str, System> = Rc::clone_from_ref_in("hello", System);
```

## `try_clone_from_ref_in`

```rust
pub fn try_clone_from_ref_in(value: &T, alloc: A) -> Result<Rc<T, A>, AllocError>
```

`impl<T: ?Sized + CloneToUninit, A: Allocator> Rc<T, A>`. Nightly-only: `clone_from_ref`.

Constructs a new `Rc<T>` with a clone of `value` in the provided allocator, returning an error if allocation fails

### Examples

```rust
#![feature(clone_from_ref)]
#![feature(allocator_ext)]
use std::rc::Rc;
use std::alloc::System;

let hello: Rc<str, System> = Rc::try_clone_from_ref_in("hello", System)?;
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1354).
