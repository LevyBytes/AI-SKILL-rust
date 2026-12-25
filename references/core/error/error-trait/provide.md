# `Error`: `provide`

```rust
fn provide<'a>(&'a self, request: &mut Request<'a>)
```

Provided. Nightly-only: `error_generic_member_access`.

Provides type-based access to context intended for error reports.

Used in conjunction with [`Request::provide_value`](../request-struct/provide-value-and-provide-value-with.md#provide_value) and [`Request::provide_ref`](../request-struct/provide-ref-and-provide-ref-with.md#provide_ref) to extract
references to member variables from `dyn Error` trait objects.

## Example

The full example is in [provide-example.rs](../../../../assets/core/provide-example.rs), 48 lines.

## Delegating Impls

**Warning**: We recommend implementors avoid delegating implementations of `provide` to
source error implementations.

This method should expose context from the current piece of the source chain only, not from
sources that are exposed in the chain of sources. Delegating `provide` implementations cause
the same context to be provided by multiple errors in the chain of sources which can cause
unintended duplication of information in error reports or require heuristics to deduplicate.

In other words, the following implementation pattern for `provide` is discouraged and should
not be used for [`Error`](error-trait.md) types exposed in public APIs to third parties.

```rust
# #![feature(error_generic_member_access)]
# use core::fmt;
# use core::error::Request;
# #[derive(Debug)]
struct MyError {
    source: Error,
}
# #[derive(Debug)]
# struct Error;
# impl fmt::Display for Error {
#     fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
#         write!(f, "Example Source Error")
#     }
# }
# impl fmt::Display for MyError {
#     fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
#         write!(f, "Example Error")
#     }
# }
# impl std::error::Error for Error { }

impl std::error::Error for MyError {
    fn source(&self) -> Option<&(dyn std::error::Error + 'static)> {
        Some(&self.source)
    }

    fn provide<'a>(&'a self, request: &mut Request<'a>) {
        self.source.provide(request) // <--- Discouraged
    }
}
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs#L260).
