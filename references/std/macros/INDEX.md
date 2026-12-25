# Macros of `std`

- Open when code must print to the standard output, with a newline. [`std::println` macro](println-macro.md).
- Open when code must print to the standard output. [`std::print` macro](print-macro.md).
- Open when an item of `std::macros` is not listed here because `core` defines it, such as `panic!`, `compile_error!` and `view_type!`. [`core::macros`](../../core/macros/INDEX.md).
- Open when printing an expression with its file and line and still using its value, or asking whether that works in release builds. [`std::dbg!` macro](dbg-macro.md).
- Open when placing `dbg!` inside an expression, or when it moves a value that is still needed. [`std::dbg!`: examples with method calls, recursion, moved values and several arguments](dbg-further-examples.md).
- Open when writing error or progress messages to stderr instead of the program's normal output. [`std::eprint!` and `std::eprintln!`](eprint-and-eprintln.md).
- Open when using `thread_local`: declare a new thread local storage key of type `std::thread::LocalKey`. [`std::thread_local` macro](thread-local-macro.md).
- Open when stopping the current thread with a message, no message or another payload, or asking for the program's exit code. [`std::panic!` macro](panic-macro.md).
- Open when deciding whether a failure is a bug or an expected case that the caller handles. [`panic!` or `Result`: when to use which](panic-when-to-use-panic-vs-result.md).
- Open when `panic!` with a single argument prints braces literally or fails to compile after an edition change. [`std::panic!`: differences between editions](panic-editions.md).
- Open when code must create a `HashMap` containing the arguments. [`std::hash_map` macro](hash-map-macro.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
