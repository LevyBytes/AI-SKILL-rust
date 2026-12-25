# `std::error::Report`: same output for `Display` and `Debug`

## Output consistency

Report prints the same output via `Display` and `Debug`, so it works well with
[`Result::unwrap`](../../../core/result/result-enum/unwrap.md)/[`Result::expect`](../../../core/result/result-enum/expect.md) which print their `Err` variant via `Debug`:

```rust,should_panic
#![feature(error_reporter)]
use std::error::Report;
# use std::error::Error;
# use std::fmt;
# #[derive(Debug)]
# struct SuperError {
#     source: SuperErrorSideKick,
# }
# impl fmt::Display for SuperError {
#     fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
#         write!(f, "SuperError is here!")
#     }
# }
# impl Error for SuperError {
#     fn source(&self) -> Option<&(dyn Error + 'static)> {
#         Some(&self.source)
#     }
# }
# #[derive(Debug)]
# struct SuperErrorSideKick;
# impl fmt::Display for SuperErrorSideKick {
#     fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
#         write!(f, "SuperErrorSideKick is here!")
#     }
# }
# impl Error for SuperErrorSideKick {}
# fn get_super_error() -> Result<(), SuperError> {
#     Err(SuperError { source: SuperErrorSideKick })
# }

get_super_error().map_err(Report::new).unwrap();
```

This example produces the following output:

```console
thread 'main' panicked at src/error.rs:34:40:
called `Result::unwrap()` on an `Err` value: SuperError is here!: SuperErrorSideKick is here!
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/error.rs#L221).
