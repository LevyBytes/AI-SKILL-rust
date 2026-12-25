# `std::error::Report` struct

- Open when printing an error together with the chain of its sources. [`std::error::Report`: declaration, example and `new`](report-struct-example-and-new.md).
- Open when `unwrap` or `expect` should print a readable error chain instead of the derived debug form. [`std::error::Report`: same output for `Display` and `Debug`](output-consistency.md).
- Open when a program that ends with `Err` should show its sources on one line through `?`. [`std::error::Report`: returning it from `main`](return-from-main.md).
- Open when a `Report` made by `?` prints on a single line and should use several lines and include a stack trace. [`std::error::Report`: multi-line output with a backtrace from `main`](pretty-reports-with-backtraces-from-main.md).
- Open when using `pretty` on `Report`: enable pretty-printing the report across multiple lines. [`Report`: `pretty`](pretty.md).
- Open when using `show_backtrace` on `Report`: display backtrace if available when using pretty output format. [`Report`: `show_backtrace`](show-backtrace.md).
- Open when a bound or conversion depends on which traits `Report` implements. [Traits implemented by `Report`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
