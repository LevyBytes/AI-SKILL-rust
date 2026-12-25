# `std::error`: `request_value` and `request_ref`

## `request_value`

```rust
pub fn request_value<'a, T>(err: &'a (impl Error + ?Sized)) -> Option<T>
where
    T: 'static,
```

`std::error::request_value`, also `core::error::request_value`. Nightly-only: `error_generic_member_access`.

Requests a value of type `T` from the given `impl Error`.

### Examples

Get a string value from an error.

```rust
#![feature(error_generic_member_access)]
use std::error::Error;
use core::error::request_value;

fn get_string(err: &impl Error) -> String {
    request_value::<String>(err).unwrap()
}
```

## `request_ref`

```rust
pub fn request_ref<'a, T>(err: &'a (impl Error + ?Sized)) -> Option<&'a T>
where
    T: 'static + ?Sized,
```

`std::error::request_ref`, also `core::error::request_ref`. Nightly-only: `error_generic_member_access`.

Requests a reference of type `T` from the given `impl Error`.

### Examples

Get a string reference from an error.

```rust
#![feature(error_generic_member_access)]
use core::error::Error;
use core::error::request_ref;

fn get_str(err: &impl Error) -> &str {
    request_ref::<str>(err).unwrap()
}
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs#L450).
