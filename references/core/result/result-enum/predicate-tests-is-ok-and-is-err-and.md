# `Result`: testing the value with `is_ok_and` and `is_err_and`

## `is_ok_and`

```rust
#[must_use]
pub fn is_ok_and<F>(self, f: F) -> bool
where
    F: FnOnce(T) -> bool,
```

`impl<T, E> Result<T, E>`. Stable since 1.70.0; const is nightly-only: `const_result_trait_fn`.

Returns `true` if the result is [`Ok`](result-enum.md) and the value inside of it matches a predicate.

### Examples

```rust
let x: Result<u32, &str> = Ok(2);
assert_eq!(x.is_ok_and(|x| x > 1), true);

let x: Result<u32, &str> = Ok(0);
assert_eq!(x.is_ok_and(|x| x > 1), false);

let x: Result<u32, &str> = Err("hey");
assert_eq!(x.is_ok_and(|x| x > 1), false);

let x: Result<String, &str> = Ok("ownership".to_string());
assert_eq!(x.as_ref().is_ok_and(|x| x.len() > 1), true);
println!("still alive {:?}", x);
```

## `is_err_and`

```rust
#[must_use]
pub fn is_err_and<F>(self, f: F) -> bool
where
    F: FnOnce(E) -> bool,
```

`impl<T, E> Result<T, E>`. Stable since 1.70.0; const is nightly-only: `const_result_trait_fn`.

Returns `true` if the result is [`Err`](result-enum.md) and the value inside of it matches a predicate.

### Examples

```rust
use std::io::{Error, ErrorKind};

let x: Result<u32, Error> = Err(Error::new(ErrorKind::NotFound, "!"));
assert_eq!(x.is_err_and(|x| x.kind() == ErrorKind::NotFound), true);

let x: Result<u32, Error> = Err(Error::new(ErrorKind::PermissionDenied, "!"));
assert_eq!(x.is_err_and(|x| x.kind() == ErrorKind::NotFound), false);

let x: Result<u32, Error> = Ok(123);
assert_eq!(x.is_err_and(|x| x.kind() == ErrorKind::NotFound), false);

let x: Result<u32, String> = Err("ownership".to_string());
assert_eq!(x.as_ref().is_err_and(|x| x.len() > 1), true);
println!("still alive {:?}", x);
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L620).
