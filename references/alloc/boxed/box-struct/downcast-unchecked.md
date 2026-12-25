# `Box`: `downcast_unchecked` of `dyn Any`, `dyn Any + Send` and `dyn Any + Send + Sync`

## `downcast_unchecked`

```rust
pub unsafe fn downcast_unchecked<T: Any>(self) -> Box<T, A>
```

`impl<A: Allocator> Box<dyn Any, A>`. Nightly-only: `downcast_unchecked`.

Downcasts the box to a concrete type.

For a safe alternative see [`downcast`](downcast.md#downcast).

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;

let x: Box<dyn Any> = Box::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked::<usize>(), 1);
}
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

## `downcast_unchecked` for `Box<dyn Any + Send, A>`

```rust
pub unsafe fn downcast_unchecked<T: Any>(self) -> Box<T, A>
```

`impl<A: Allocator> Box<dyn Any + Send, A>`. Nightly-only: `downcast_unchecked`.

Downcasts the box to a concrete type.

For a safe alternative see [`downcast`](downcast.md#downcast).

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;

let x: Box<dyn Any + Send> = Box::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked::<usize>(), 1);
}
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

## `downcast_unchecked` for `Box<dyn Any + Send + Sync, A>`

```rust
pub unsafe fn downcast_unchecked<T: Any>(self) -> Box<T, A>
```

`impl<A: Allocator> Box<dyn Any + Send + Sync, A>`. Nightly-only: `downcast_unchecked`.

Downcasts the box to a concrete type.

For a safe alternative see [`downcast`](downcast.md#downcast).

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;

let x: Box<dyn Any + Send + Sync> = Box::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked::<usize>(), 1);
}
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L367).
