# `Box`: `From<String>` and `From<&str>` for `Box<dyn Error>`

## `From<String>` for `Box<dyn Error + Send + Sync + 'a>`

```rust
impl<'a> From<String> for Box<dyn Error + Send + Sync + 'a> {
    fn from(err: String) -> Box<dyn Error + Send + Sync + 'a>;
}
```

Stable since 1.0.0.

Converts a [`String`](../../../string/string-struct/string-struct.md) into a box of dyn [`Error`](../../../../core/error/error-trait/error-trait.md) + [`Send`](../../../../core/marker/send-trait.md) + [`Sync`](../../../../core/marker/sync-trait.md).

### Examples

```rust
use std::error::Error;

let a_string_error = "a string error".to_string();
let a_boxed_error = Box::<dyn Error + Send + Sync>::from(a_string_error);
assert!(
    size_of::<Box<dyn Error + Send + Sync>>() == size_of_val(&a_boxed_error))
```

## `From<String>` for `Box<dyn Error + 'a>`

```rust
impl<'a> From<String> for Box<dyn Error + 'a> {
    fn from(str_err: String) -> Box<dyn Error + 'a>;
}
```

Stable since 1.6.0.

Converts a [`String`](../../../string/string-struct/string-struct.md) into a box of dyn [`Error`](../../../../core/error/error-trait/error-trait.md).

### Examples

```rust
use std::error::Error;

let a_string_error = "a string error".to_string();
let a_boxed_error = Box::<dyn Error>::from(a_string_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

## `From<&str>` for `Box<dyn Error + Send + Sync + 'a>`

```rust
impl<'a> From<&str> for Box<dyn Error + Send + Sync + 'a> {
    fn from(err: &str) -> Box<dyn Error + Send + Sync + 'a>;
}
```

Stable since 1.0.0.

Converts a [`str`](../../../../core/primitive-types/str-type/str-type.md) into a box of dyn [`Error`](../../../../core/error/error-trait/error-trait.md) + [`Send`](../../../../core/marker/send-trait.md) + [`Sync`](../../../../core/marker/sync-trait.md).

### Examples

```rust
use std::error::Error;

let a_str_error = "a str error";
let a_boxed_error = Box::<dyn Error + Send + Sync>::from(a_str_error);
assert!(
    size_of::<Box<dyn Error + Send + Sync>>() == size_of_val(&a_boxed_error))
```

## `From<&str>` for `Box<dyn Error + 'a>`

```rust
impl<'a> From<&str> for Box<dyn Error + 'a> {
    fn from(err: &str) -> Box<dyn Error + 'a>;
}
```

Stable since 1.6.0.

Converts a [`str`](../../../../core/primitive-types/str-type/str-type.md) into a box of dyn [`Error`](../../../../core/error/error-trait/error-trait.md).

### Examples

```rust
use std::error::Error;

let a_str_error = "a str error";
let a_boxed_error = Box::<dyn Error>::from(a_str_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L572).
