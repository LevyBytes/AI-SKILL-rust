# `Box`: `From<E>` for `Box<dyn Error>` and `Box<dyn Error + Send + Sync>`

## `From<E>` for `Box<dyn Error + 'a>`

```rust
impl<'a, E: Error + 'a> From<E> for Box<dyn Error + 'a> {
    fn from(err: E) -> Box<dyn Error + 'a>;
}
```

Stable since 1.0.0.

Converts a type of [`Error`](../../../../core/error/error-trait/error-trait.md) into a box of dyn [`Error`](../../../../core/error/error-trait/error-trait.md).

### Examples

```rust
use std::error::Error;
use std::fmt;

#[derive(Debug)]
struct AnError;

impl fmt::Display for AnError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "An error")
    }
}

impl Error for AnError {}

let an_error = AnError;
assert!(0 == size_of_val(&an_error));
let a_boxed_error = Box::<dyn Error>::from(an_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

## `From<E>` for `Box<dyn Error + Send + Sync + 'a>`

```rust
impl<'a, E: Error + Send + Sync + 'a> From<E> for Box<dyn Error + Send + Sync + 'a> {
    fn from(err: E) -> Box<dyn Error + Send + Sync + 'a>;
}
```

Stable since 1.0.0.

Converts a type of [`Error`](../../../../core/error/error-trait/error-trait.md) + [`Send`](../../../../core/marker/send-trait.md) + [`Sync`](../../../../core/marker/sync-trait.md) into a box of
dyn [`Error`](../../../../core/error/error-trait/error-trait.md) + [`Send`](../../../../core/marker/send-trait.md) + [`Sync`](../../../../core/marker/sync-trait.md).

### Examples

```rust
use std::error::Error;
use std::fmt;

#[derive(Debug)]
struct AnError;

impl fmt::Display for AnError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "An error")
    }
}

impl Error for AnError {}

unsafe impl Send for AnError {}

unsafe impl Sync for AnError {}

let an_error = AnError;
assert!(0 == size_of_val(&an_error));
let a_boxed_error = Box::<dyn Error + Send + Sync>::from(an_error);
assert!(
    size_of::<Box<dyn Error + Send + Sync>>() == size_of_val(&a_boxed_error))
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L502).
