# `std::error::Error` trait

`std::error::Error`, also `core::error::Error`.

```rust
pub trait Error: Debug + Display
```

Stable since 1.0.0.

`Error` is a trait representing the basic expectations for error values,
i.e., values of type `E` in [`Result<T, E>`](../../result/result-enum/result-enum.md).

Errors must describe themselves through the [`Display`](../../fmt/display-trait.md) and [`Debug`](../../fmt/debug-trait/debug-trait.md)
traits. Error messages are typically concise lowercase sentences without
trailing punctuation:

```rust
let err = "NaN".parse::<u32>().unwrap_err();
assert_eq!(err.to_string(), "invalid digit found in string");
```

## Error source

Errors may provide cause information. [`Error::source()`](source-and-sources.md#source) is generally
used when errors cross "abstraction boundaries". If one module must report
an error that is caused by an error from a lower-level module, it can allow
accessing that error via `Error::source()`. This makes it possible for the
high-level module to provide its own errors while also revealing some of the
implementation for debugging.

In error types that wrap an underlying error, the underlying error
should be either returned by the outer error's `Error::source()`, or rendered
by the outer error's `Display` implementation, but not both.

## Example

Implementing the `Error` trait only requires that `Debug` and `Display` are implemented too.

```rust
use std::error::Error;
use std::fmt;
use std::path::PathBuf;

#[derive(Debug)]
struct ReadConfigError {
    path: PathBuf
}

impl fmt::Display for ReadConfigError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let path = self.path.display();
        write!(f, "unable to read configuration at {path}")
    }
}

impl Error for ReadConfigError {}
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs#L59).
