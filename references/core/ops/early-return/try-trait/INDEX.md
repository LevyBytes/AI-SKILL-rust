# `std::ops::Try` trait, with its methods

- Open when implementing, calling or bounding on `Try`, the `?` operator and `try {}` blocks. [`std::ops::Try` trait](try-trait.md).
- Open when a helper must accept closures that return `Option`, `Result` or `ControlFlow`. [`Try`: writing generic code such as `try_fold`](using-try-in-generic-code.md).
- Open when a generic function returns a different success type than its closure and must convert the failure part. [`Try`: rebuilding the output type from a residual](rebuilding-the-output-type-from-a-residual.md).
- Open when a success value has to be wrapped back into the fallible type, as at the end of a `try` block. [`Try`: `Output` and `from_output`](output-and-from-output.md).
- Open when an implementation must decide when `?` goes on and what it carries out of the function. [`Try`: `branch` and `Residual`](branch-and-residual.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
