# `Arc`: `downcast` and `downcast_unchecked` of a shared `dyn Any`

## `downcast`

```rust
pub fn downcast<T>(self) -> Result<Arc<T, A>, Self>
where
    T: Any + Send + Sync,
```

`impl<A: Allocator> Arc<dyn Any + Send + Sync, A>`. Stable since 1.29.0.

Attempts to downcast the `Arc<dyn Any + Send + Sync>` to a concrete type.

### Examples

```rust
use std::any::Any;
use std::sync::Arc;

fn print_if_string(value: Arc<dyn Any + Send + Sync>) {
    if let Ok(string) = value.downcast::<String>() {
        println!("String ({}): {}", string.len(), string);
    }
}

let my_string = "Hello World".to_string();
print_if_string(Arc::new(my_string));
print_if_string(Arc::new(0i8));
```

## `downcast_unchecked`

```rust
pub unsafe fn downcast_unchecked<T>(self) -> Arc<T, A>
where
    T: Any + Send + Sync,
```

`impl<A: Allocator> Arc<dyn Any + Send + Sync, A>`. Nightly-only: `downcast_unchecked`.

Downcasts the `Arc<dyn Any + Send + Sync>` to a concrete type.

For a safe alternative see [`downcast`](#downcast).

### Examples

```rust
#![feature(downcast_unchecked)]

use std::any::Any;
use std::sync::Arc;

let x: Arc<dyn Any + Send + Sync> = Arc::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked::<usize>(), 1);
}
```

### Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3056).
