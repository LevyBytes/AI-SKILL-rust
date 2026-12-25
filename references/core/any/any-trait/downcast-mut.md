# `dyn Any`: `downcast_mut`

## `downcast_mut`

```rust
pub fn downcast_mut<T: Any>(&mut self) -> Option<&mut T>
```

`impl dyn Any`. Stable since 1.0.0.

Returns some mutable reference to the inner value if it is of type `T`, or
`None` if it isn't.

### Examples

```rust
use std::any::Any;

fn modify_if_u32(s: &mut dyn Any) {
    if let Some(num) = s.downcast_mut::<u32>() {
        *num = 42;
    }
}

let mut x = 10u32;
let mut s = "starlord".to_string();

modify_if_u32(&mut x);
modify_if_u32(&mut s);

assert_eq!(x, 42);
assert_eq!(&s, "starlord");
```

## `downcast_mut` for `dyn Any + Send`

```rust
pub fn downcast_mut<T: Any>(&mut self) -> Option<&mut T>
```

`impl dyn Any + Send`. Stable since 1.0.0.

Forwards to the method defined on the type `dyn Any`.

### Examples

```rust
use std::any::Any;

fn modify_if_u32(s: &mut (dyn Any + Send)) {
    if let Some(num) = s.downcast_mut::<u32>() {
        *num = 42;
    }
}

let mut x = 10u32;
let mut s = "starlord".to_string();

modify_if_u32(&mut x);
modify_if_u32(&mut s);

assert_eq!(x, 42);
assert_eq!(&s, "starlord");
```

## `downcast_mut` for `dyn Any + Send + Sync`

```rust
pub fn downcast_mut<T: Any>(&mut self) -> Option<&mut T>
```

`impl dyn Any + Send + Sync`. Stable since 1.28.0.

Forwards to the method defined on the type `Any`.

### Examples

```rust
use std::any::Any;

fn modify_if_u32(s: &mut (dyn Any + Send + Sync)) {
    if let Some(num) = s.downcast_mut::<u32>() {
        *num = 42;
    }
}

let mut x = 10u32;
let mut s = "starlord".to_string();

modify_if_u32(&mut x);
modify_if_u32(&mut s);

assert_eq!(x, 42);
assert_eq!(&s, "starlord");
```

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L264).
