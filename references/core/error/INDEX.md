# `std::error` module: the `Error` trait and error handling

- Open when deciding whether a failure is a bug that should panic or an expected error to return. [`core::error` module: panics, `Result` and converting between them](error-module.md).
- Open when writing the text passed to `expect` and choosing between describing the error and stating the precondition. [`core::error`: wording `expect` messages](expect-message-styles.md).
- Open when a custom error type is written, its causes are followed or a boxed error is turned back into its type. [`std::error::Error` trait and its methods](error-trait/INDEX.md).
- Open when an error's `provide` method answers a request for typed context. [`std::error::Request` struct and its methods](request-struct/INDEX.md).
- Open when a reporter asks an error for a value or reference of a given type. [`std::error`: `request_value` and `request_ref`](request-value-and-request-ref.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
