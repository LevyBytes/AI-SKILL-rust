# `clippy::map_err_ignore` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.48.0.

Message: `map_err` should not ignore the original error

## What it does

Checks for instances of `map_err(|_| Some::Enum)`

## Why restrict this?

This `map_err` throws away the original error rather than allowing the enum to
contain and report the cause of the error.

## Example

Before:

```rust,no_run
use std::fmt;

#[derive(Debug)]
enum Error {
    Indivisible,
    Remainder(u8),
}

impl fmt::Display for Error {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Error::Indivisible => write!(f, "could not divide input by three"),
            Error::Remainder(remainder) => write!(
                f,
                "input is not divisible by three, remainder = {}",
                remainder
            ),
        }
    }
}

impl std::error::Error for Error {}

fn divisible_by_3(input: &str) -> Result<(), Error> {
    input
        .parse::<i32>()
        .map_err(|_| Error::Indivisible)
        .map(|v| v % 3)
        .and_then(|remainder| {
            if remainder == 0 {
                Ok(())
            } else {
                Err(Error::Remainder(remainder as u8))
            }
        })
}
```

After:

The full example is in [map-err-ignore-lint-example.rs](../../../../assets/clippy/map-err-ignore-lint-example.rs), 43 lines.

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2260).
