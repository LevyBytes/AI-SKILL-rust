# `core::panicking` module: internal panic entry points

- Open when working out how a panic in `core` reaches the handler that `std` or a `no_std` crate defines. [`core::panicking` module](panicking-module.md).
- Open when a backtrace names a panic for overflow, division by zero or a resumed coroutine. [`core::panicking::panic_const` module: panics for failed compiler checks](panic-const/INDEX.md).
- Open when reading compiler output or a backtrace that shows a panic raised with a formatted message. [`core::panicking`: `panic_fmt`, `panic_nounwind_fmt` and `const_panic_fmt`](formatted-message-entry-points.md).
- Open when reading compiler output or a backtrace that shows a panic with a constant string. [`core::panicking`: `panic`, `panic_nounwind` and `panic_nounwind_nobacktrace`](fixed-message-entry-points.md).
- Open when tracing what `panic!` or `unreachable!` expands to when given a single value. [`core::panicking`: `panic_display`, `unreachable_display` and `panic_str_2015`](display-argument-entry-points.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
