# `ThinBox`: creating one with `new`, `try_new` and `new_unsize`

## `new`

```rust
pub fn new(value: T) -> Self
```

`impl<T> ThinBox<T>`. Nightly-only: `thin_box`.

Moves a type to the heap with its [`Metadata`](../../../core/ptr/pointee-and-thin.md) stored in the heap allocation instead of on
the stack.

### Examples

```rust
#![feature(thin_box)]
use std::boxed::ThinBox;

let five = ThinBox::new(5);
```

## `try_new`

```rust
pub fn try_new(value: T) -> Result<Self, AllocError>
```

`impl<T> ThinBox<T>`. Nightly-only: `thin_box`.

Moves a type to the heap with its [`Metadata`](../../../core/ptr/pointee-and-thin.md) stored in the heap allocation instead of on
the stack. Returns an error if allocation fails, instead of aborting.

### Examples

```rust
#![feature(thin_box)]
use std::boxed::ThinBox;

let five = ThinBox::try_new(5)?;
# Ok::<(), std::alloc::AllocError>(())
```

## `new_unsize`

```rust
pub fn new_unsize<T>(value: T) -> Self
where
    T: Unsize<Dyn>,
```

`impl<Dyn: ?Sized> ThinBox<Dyn>`. Nightly-only: `thin_box`.

Moves a type to the heap with its [`Metadata`](../../../core/ptr/pointee-and-thin.md) stored in the heap allocation instead of on
the stack.

### Examples

```rust
#![feature(thin_box)]
use std::boxed::ThinBox;

let thin_slice = ThinBox::<[i32]>::new_unsize([1, 2, 3, 4]);
```

Source: [`thin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/thin.rs#L69).
