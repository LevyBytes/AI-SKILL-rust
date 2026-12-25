# `Report`: `pretty`

```rust
pub fn pretty(self, pretty: bool) -> Self
```

`impl<E> Report<E>`. Nightly-only: `error_reporter`.

Enable pretty-printing the report across multiple lines.

## Examples

```rust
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

let error = SuperError { source: SuperErrorSideKick };
let report = Report::new(error).pretty(true);
eprintln!("Error: {report:?}");
```

This example produces the following output:

```console
Error: SuperError is here!

Caused by:
      SuperErrorSideKick is here!
```

When there are multiple source errors the causes will be numbered in order of iteration
starting from the outermost error.

The full example is in [pretty-example.rs](../../../../assets/std/pretty-example.rs), 46 lines.

This example produces the following output:

```console
Error: SuperError is here!

Caused by:
   0: SuperErrorSideKick is here!
   1: SuperErrorSideKickSideKick is here!
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/error.rs#L350).
