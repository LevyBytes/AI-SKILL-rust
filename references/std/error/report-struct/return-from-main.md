# `std::error::Report`: returning it from `main`

## Return from `main`

`Report` also implements `From` for all types that implement [`Error`](../../../core/error/error-trait/error-trait.md); this when combined with
the `Debug` output means `Report` is an ideal starting place for formatting errors returned
from `main`.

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

fn main() -> Result<(), Report<SuperError>> {
    get_super_error()?;
    Ok(())
}
```

This example produces the following output:

```console
Error: SuperError is here!: SuperErrorSideKick is here!
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/error.rs#L221).
