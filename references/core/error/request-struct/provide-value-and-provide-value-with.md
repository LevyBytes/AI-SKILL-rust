# `Request`: `provide_value` and `provide_value_with`

## `provide_value`

```rust
pub fn provide_value<T>(&mut self, value: T) -> &mut Self
where
    T: 'static,
```

`impl<'a> Request<'a>`. Nightly-only: `error_generic_member_access`.

Provides a value or other type with only static lifetimes.

### Examples

Provides an `u8`.

```rust
#![feature(error_generic_member_access)]

use core::error::Request;

#[derive(Debug)]
struct SomeConcreteType { field: u8 }

impl std::fmt::Display for SomeConcreteType {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{} failed", self.field)
    }
}

impl std::error::Error for SomeConcreteType {
    fn provide<'a>(&'a self, request: &mut Request<'a>) {
        request.provide_value::<u8>(self.field);
    }
}
```

## `provide_value_with`

```rust
pub fn provide_value_with<T>(&mut self, fulfil: impl FnOnce() -> T) -> &mut Self
where
    T: 'static,
```

`impl<'a> Request<'a>`. Nightly-only: `error_generic_member_access`.

Provides a value or other type with only static lifetimes computed using a closure.

### Examples

Provides a `String` by cloning.

```rust
#![feature(error_generic_member_access)]

use core::error::Request;

#[derive(Debug)]
struct SomeConcreteType { field: String }

impl std::fmt::Display for SomeConcreteType {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{} failed", self.field)
    }
}

impl std::error::Error for SomeConcreteType {
    fn provide<'a>(&'a self, request: &mut Request<'a>) {
        request.provide_value_with::<String>(|| self.field.clone());
    }
}
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs#L618).
