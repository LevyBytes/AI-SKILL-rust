# `dyn Any`: `downcast_unchecked_mut`

## `downcast_unchecked_mut`

```rust
pub unsafe fn downcast_unchecked_mut<T: Any>(&mut self) -> &mut T
```

`impl dyn Any`. Nightly-only: `downcast_unchecked`.

Returns a mutable reference to the inner value as type `dyn T`.

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;

let mut x: Box<dyn Any> = Box::new(1_usize);

unsafe {
    *x.downcast_unchecked_mut::<usize>() += 1;
}

assert_eq!(*x.downcast_ref::<usize>().unwrap(), 2);
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

## `downcast_unchecked_mut` for `dyn Any + Send`

```rust
pub unsafe fn downcast_unchecked_mut<T: Any>(&mut self) -> &mut T
```

`impl dyn Any + Send`. Nightly-only: `downcast_unchecked`.

Forwards to the method defined on the type `dyn Any`.

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;

let mut x: Box<dyn Any> = Box::new(1_usize);

unsafe {
    *x.downcast_unchecked_mut::<usize>() += 1;
}

assert_eq!(*x.downcast_ref::<usize>().unwrap(), 2);
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

## `downcast_unchecked_mut` for `dyn Any + Send + Sync`

```rust
pub unsafe fn downcast_unchecked_mut<T: Any>(&mut self) -> &mut T
```

`impl dyn Any + Send + Sync`. Nightly-only: `downcast_unchecked`.

Forwards to the method defined on the type `Any`.

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;

let mut x: Box<dyn Any> = Box::new(1_usize);

unsafe {
    *x.downcast_unchecked_mut::<usize>() += 1;
}

assert_eq!(*x.downcast_ref::<usize>().unwrap(), 2);
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L327).
