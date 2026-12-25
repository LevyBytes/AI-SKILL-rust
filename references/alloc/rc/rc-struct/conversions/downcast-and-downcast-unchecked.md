# `Rc`: `downcast` and `downcast_unchecked` of a shared `dyn Any`

## `downcast`

```rust
pub fn downcast<T: Any>(self) -> Result<Rc<T, A>, Self>
```

`impl<A: Allocator> Rc<dyn Any, A>`. Stable since 1.29.0.

Attempts to downcast the `Rc<dyn Any>` to a concrete type.

### Examples

```rust
use std::any::Any;
use std::rc::Rc;

fn print_if_string(value: Rc<dyn Any>) {
    if let Ok(string) = value.downcast::<String>() {
        println!("String ({}): {}", string.len(), string);
    }
}

let my_string = "Hello World".to_string();
print_if_string(Rc::new(my_string));
print_if_string(Rc::new(0i8));
```

## `downcast_unchecked`

```rust
pub unsafe fn downcast_unchecked<T: Any>(self) -> Rc<T, A>
```

`impl<A: Allocator> Rc<dyn Any, A>`. Nightly-only: `downcast_unchecked`.

Downcasts the `Rc<dyn Any>` to a concrete type.

For a safe alternative see [`downcast`](#downcast).

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;
use std::rc::Rc;

let x: Rc<dyn Any> = Rc::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked::<usize>(), 1);
}
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2275).
