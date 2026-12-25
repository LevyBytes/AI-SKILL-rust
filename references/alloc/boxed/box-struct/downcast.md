# `Box`: `downcast` of `dyn Any`, `dyn Any + Send` and `dyn Any + Send + Sync`

## `downcast`

```rust
pub fn downcast<T: Any>(self) -> Result<Box<T, A>, Self>
```

`impl<A: Allocator> Box<dyn Any, A>`. Stable since 1.0.0.

Attempts to downcast the box to a concrete type.

### Examples

```rust
use std::any::Any;

fn print_if_string(value: Box<dyn Any>) {
    if let Ok(string) = value.downcast::<String>() {
        println!("String ({}): {}", string.len(), string);
    }
}

let my_string = "Hello World".to_string();
print_if_string(Box::new(my_string));
print_if_string(Box::new(0i8));
```

## `downcast` for `Box<dyn Any + Send, A>`

```rust
pub fn downcast<T: Any>(self) -> Result<Box<T, A>, Self>
```

`impl<A: Allocator> Box<dyn Any + Send, A>`. Stable since 1.0.0.

Attempts to downcast the box to a concrete type.

### Examples

```rust
use std::any::Any;

fn print_if_string(value: Box<dyn Any + Send>) {
    if let Ok(string) = value.downcast::<String>() {
        println!("String ({}): {}", string.len(), string);
    }
}

let my_string = "Hello World".to_string();
print_if_string(Box::new(my_string));
print_if_string(Box::new(0i8));
```

## `downcast` for `Box<dyn Any + Send + Sync, A>`

```rust
pub fn downcast<T: Any>(self) -> Result<Box<T, A>, Self>
```

`impl<A: Allocator> Box<dyn Any + Send + Sync, A>`. Stable since 1.51.0.

Attempts to downcast the box to a concrete type.

### Examples

```rust
use std::any::Any;

fn print_if_string(value: Box<dyn Any + Send + Sync>) {
    if let Ok(string) = value.downcast::<String>() {
        println!("String ({}): {}", string.len(), string);
    }
}

let my_string = "Hello World".to_string();
print_if_string(Box::new(my_string));
print_if_string(Box::new(0i8));
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L336).
