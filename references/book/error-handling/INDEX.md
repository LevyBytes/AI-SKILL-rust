# Error Handling

- Open when asking what Rust offers in place of exceptions. [Error Handling: recoverable errors with `Result` and unrecoverable errors with `panic!`](recoverable-and-unrecoverable-errors.md).
- Open when a program should stop at once, or its binary should shrink with `panic = 'abort'`. [Unrecoverable Errors with `panic!`: Unwinding, aborting and calling `panic!`](unwinding-aborting-and-calling-panic.md).
- Open when finding the line of your own code behind a panic with `RUST_BACKTRACE=1`. [Reading a `panic!` backtrace](reading-a-panic-backtrace.md).
- Open when asking what `T` and `E` stand for in the return type of a fallible call. [Recoverable Errors with `Result`: the `Result` enum returned by `File::open`](the-result-enum-returned-by-file-open.md).
- Open when taking the value from `Ok` and reacting to `Err`. [Handling `Result` variants with `match`](handling-result-variants-with-match.md).
- Open when a missing file should be created but other failures should still stop the program. [Matching on Different Errors with `ErrorKind`](matching-on-different-errors.md).
- Open when choosing between the two calls when failure should end the program. [Shortcuts for Panic on Error: `unwrap` and `expect`](shortcuts-for-panic-on-error.md).
- Open when the caller, not this function, should decide what to do about a failure. [Propagating Errors with `match` and early returns](propagating-errors.md).
- Open when replacing a `match` that returns `Err` early, and asking how `From` converts the error. [The `?` Operator Shortcut: Propagating errors with the `?` operator](propagating-errors-with-the-operator.md).
- Open when shortening a function that opens a file and reads all of it. [Chaining calls after `?`, and `fs::read_to_string`](chaining-calls-after-and-fs-read-to-string.md).
- Open when the compiler reports E0277 for a question mark in a function that returns `()`. [Where to Use the `?` Operator: Functions where `?` can be used](functions-where-can-be-used.md).
- Open when errors in `main` should end the program with a nonzero exit code through `Box<dyn Error>`. [Returning `Result` from `main`](returning-result-from-main.md).
- Open when deciding whether `unwrap` or `expect` is fine in this place. [To `panic!` or Not to `panic!`: examples, prototype code, tests and calls that cannot fail](when-panicking-is-acceptable.md).
- Open when bad state, broken contracts or harmful values reach library code and panic competes with `Result`. [Guidelines for Error Handling](guidelines-for-error-handling.md).
- Open when every function would have to check again that a number lies in range. [Custom Types for Validation: Why a validated type beats repeated checks](why-a-validated-type-beats-repeated-checks.md).
- Open when a constructor should reject values outside 1 to 100 and keep its field private. [A `Guess` type that validates its value](a-guess-type-that-validates-its-value.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
