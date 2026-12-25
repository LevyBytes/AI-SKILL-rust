# `Rc`: allocating a value with `new` and `try_new`

## `new`

```rust
pub fn new(value: T) -> Rc<T>
```

`impl<T> Rc<T>`. Stable since 1.0.0.

Constructs a new `Rc<T>`.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);
```

## `try_new`

```rust
pub fn try_new(value: T) -> Result<Rc<T>, AllocError>
```

`impl<T> Rc<T>`. Nightly-only: `allocator_ext`.

Constructs a new `Rc<T>`, returning an error if the allocation fails

### Examples

```rust
#![feature(allocator_ext)]
use std::rc::Rc;

let five = Rc::try_new(5);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L428).
