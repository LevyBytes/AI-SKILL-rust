# `dyn Any`: testing the type with `is`

## `is`

```rust
pub fn is<T: Any>(&self) -> bool
```

`impl dyn Any`. Stable since 1.0.0.

Returns `true` if the inner type is the same as `T`.

### Examples

```rust
use std::any::Any;

fn is_string(s: &dyn Any) {
    if s.is::<String>() {
        println!("It's a string!");
    } else {
        println!("Not a string...");
    }
}

is_string(&0);
is_string(&"cookie monster".to_string());
```

## `is` for `dyn Any + Send`

```rust
pub fn is<T: Any>(&self) -> bool
```

`impl dyn Any + Send`. Stable since 1.0.0.

Forwards to the method defined on the type `dyn Any`.

### Examples

```rust
use std::any::Any;

fn is_string(s: &(dyn Any + Send)) {
    if s.is::<String>() {
        println!("It's a string!");
    } else {
        println!("Not a string...");
    }
}

is_string(&0);
is_string(&"cookie monster".to_string());
```

## `is` for `dyn Any + Send + Sync`

```rust
pub fn is<T: Any>(&self) -> bool
```

`impl dyn Any + Send + Sync`. Stable since 1.28.0.

Forwards to the method defined on the type `Any`.

### Examples

```rust
use std::any::Any;

fn is_string(s: &(dyn Any + Send + Sync)) {
    if s.is::<String>() {
        println!("It's a string!");
    } else {
        println!("Not a string...");
    }
}

is_string(&0);
is_string(&"cookie monster".to_string());
```

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L196).
