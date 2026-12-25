# `dyn Any`: `downcast_ref`

## `downcast_ref`

```rust
pub fn downcast_ref<T: Any>(&self) -> Option<&T>
```

`impl dyn Any`. Stable since 1.0.0.

Returns some reference to the inner value if it is of type `T`, or
`None` if it isn't.

### Examples

```rust
use std::any::Any;

fn print_if_string(s: &dyn Any) {
    if let Some(string) = s.downcast_ref::<String>() {
        println!("It's a string({}): '{}'", string.len(), string);
    } else {
        println!("Not a string...");
    }
}

print_if_string(&0);
print_if_string(&"cookie monster".to_string());
```

## `downcast_ref` for `dyn Any + Send`

```rust
pub fn downcast_ref<T: Any>(&self) -> Option<&T>
```

`impl dyn Any + Send`. Stable since 1.0.0.

Forwards to the method defined on the type `dyn Any`.

### Examples

```rust
use std::any::Any;

fn print_if_string(s: &(dyn Any + Send)) {
    if let Some(string) = s.downcast_ref::<String>() {
        println!("It's a string({}): '{}'", string.len(), string);
    } else {
        println!("Not a string...");
    }
}

print_if_string(&0);
print_if_string(&"cookie monster".to_string());
```

## `downcast_ref` for `dyn Any + Send + Sync`

```rust
pub fn downcast_ref<T: Any>(&self) -> Option<&T>
```

`impl dyn Any + Send + Sync`. Stable since 1.28.0.

Forwards to the method defined on the type `Any`.

### Examples

```rust
use std::any::Any;

fn print_if_string(s: &(dyn Any + Send + Sync)) {
    if let Some(string) = s.downcast_ref::<String>() {
        println!("It's a string({}): '{}'", string.len(), string);
    } else {
        println!("Not a string...");
    }
}

print_if_string(&0);
print_if_string(&"cookie monster".to_string());
```

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L228).
