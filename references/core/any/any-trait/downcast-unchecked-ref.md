# `dyn Any`: `downcast_unchecked_ref`

## `downcast_unchecked_ref`

```rust
pub unsafe fn downcast_unchecked_ref<T: Any>(&self) -> &T
```

`impl dyn Any`. Nightly-only: `downcast_unchecked`.

Returns a reference to the inner value as type `dyn T`.

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;

let x: Box<dyn Any> = Box::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked_ref::<usize>(), 1);
}
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

## `downcast_unchecked_ref` for `dyn Any + Send`

```rust
pub unsafe fn downcast_unchecked_ref<T: Any>(&self) -> &T
```

`impl dyn Any + Send`. Nightly-only: `downcast_unchecked`.

Forwards to the method defined on the type `dyn Any`.

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;

let x: Box<dyn Any> = Box::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked_ref::<usize>(), 1);
}
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

## `downcast_unchecked_ref` for `dyn Any + Send + Sync`

```rust
pub unsafe fn downcast_unchecked_ref<T: Any>(&self) -> &T
```

`impl dyn Any + Send + Sync`. Nightly-only: `downcast_unchecked`.

Forwards to the method defined on the type `Any`.

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;

let x: Box<dyn Any> = Box::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked_ref::<usize>(), 1);
}
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L297).
