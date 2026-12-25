# `Rc`: using a custom allocator with `new_in`, `try_new_in` and `allocator`

## `new_in`

```rust
pub fn new_in(value: T, alloc: A) -> Rc<T, A>
```

`impl<T, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Rc` in the provided allocator.

### Examples

```rust
#![feature(allocator_ext)]

use std::rc::Rc;
use std::alloc::System;

let five = Rc::new_in(5, System);
```

## `try_new_in`

```rust
pub fn try_new_in(value: T, alloc: A) -> Result<Self, AllocError>
```

`impl<T, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Rc<T>` in the provided allocator, returning an error if the allocation
fails

### Examples

```rust
#![feature(allocator_ext)]
use std::rc::Rc;
use std::alloc::System;

let five = Rc::try_new_in(5, System);
# Ok::<(), std::alloc::AllocError>(())
```

## `allocator`

```rust
pub fn allocator(this: &Self) -> &A
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

Note: this is an associated function, which means that you have
to call it as `Rc::allocator(&r)` instead of `r.allocator()`. This
is so that there is no conflict with a method on the inner type.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L680).
