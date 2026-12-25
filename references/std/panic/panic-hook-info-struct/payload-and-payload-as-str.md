# `PanicHookInfo`: `payload` and `payload_as_str`

## `payload`

```rust
#[must_use]
pub fn payload(&self) -> &(dyn Any + Send)
```

`impl<'a> PanicHookInfo<'a>`. Stable since 1.10.0.

Returns the payload associated with the panic.

This will commonly, but not always, be a `&'static str` or [`String`](../../../alloc/string/string-struct/string-struct.md).
If you only care about such payloads, use [`payload_as_str`](#payload_as_str) instead.

A invocation of the `panic!()` macro in Rust 2021 or later will always result in a
panic payload of type `&'static str` or `String`.

Only an invocation of [`panic_any`](../panic-any-function.md)
(or, in Rust 2018 and earlier, `panic!(x)` where `x` is something other than a string)
can result in a panic payload other than a `&'static str` or `String`.

### Examples

```rust,should_panic
use std::panic;

panic::set_hook(Box::new(|panic_info| {
    if let Some(s) = panic_info.payload().downcast_ref::<&str>() {
        println!("panic occurred: {s:?}");
    } else if let Some(s) = panic_info.payload().downcast_ref::<String>() {
        println!("panic occurred: {s:?}");
    } else {
        println!("panic occurred");
    }
}));

panic!("Normal panic");
```

## `payload_as_str`

```rust
#[must_use]
pub fn payload_as_str(&self) -> Option<&str>
```

`impl<'a> PanicHookInfo<'a>`. Stable since 1.91.0.

Returns the payload associated with the panic, if it is a string.

This returns the payload if it is of type `&'static str` or `String`.

A invocation of the `panic!()` macro in Rust 2021 or later will always result in a
panic payload where `payload_as_str` returns `Some`.

Only an invocation of [`panic_any`](../panic-any-function.md)
(or, in Rust 2018 and earlier, `panic!(x)` where `x` is something other than a string)
can result in a panic payload where `payload_as_str` returns `None`.

### Example

```rust,should_panic
std::panic::set_hook(Box::new(|panic_info| {
    if let Some(s) = panic_info.payload_as_str() {
        println!("panic occurred: {s:?}");
    } else {
        println!("panic occurred");
    }
}));

panic!("Normal panic");
```

Source: [`panic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/panic.rs#L95).
