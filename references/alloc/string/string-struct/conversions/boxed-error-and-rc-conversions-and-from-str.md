# `String`: `From` into `Box<dyn Error>` and `Rc<str>`, and `From<&str>`

## `From<String>` for `Box<dyn Error + Send + Sync + 'a>`

```rust
impl<'a> From<String> for Box<dyn Error + Send + Sync + 'a> {
    fn from(err: String) -> Box<dyn Error + Send + Sync + 'a>;
}
```

Stable since 1.0.0.

Converts a [`String`](../string-struct.md) into a box of dyn [`Error`](../../../../core/error/error-trait/error-trait.md) + [`Send`](../../../../core/marker/send-trait.md) + [`Sync`](../../../../core/marker/sync-trait.md).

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

Converts a [`String`](../string-struct.md) into a box of dyn [`Error`](../../../../core/error/error-trait/error-trait.md).

### Examples

```rust
use std::error::Error;

let a_string_error = "a string error".to_string();
let a_boxed_error = Box::<dyn Error>::from(a_string_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

## `From<String>` for `Rc<str>`

```rust
impl From<String> for Rc<str> {
    fn from(v: String) -> Rc<str>;
}
```

Stable since 1.21.0.

Allocates a reference-counted string slice and copies `v` into it.

### Example

```rust
# use std::rc::Rc;
let original: String = "statue".to_owned();
let shared: Rc<str> = Rc::from(original);
assert_eq!("statue", &shared[..]);
```

## `From<&str>` for `String`

```rust
impl From<&str> for String {
    fn from(s: &str) -> String;
}
```

Stable since 1.0.0.

Converts a `&str` into a [`String`](../string-struct.md).

The result is allocated on the heap.

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L572), [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs), [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs).
