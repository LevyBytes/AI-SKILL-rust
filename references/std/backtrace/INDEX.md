# `std::backtrace` module

- Open when setting `RUST_BACKTRACE` or `RUST_LIB_BACKTRACE`, or when a trace lacks file names and line numbers. [`std::backtrace` module](backtrace-module.md).
- Open when working with `BacktraceStatus`, the current status of a backtrace, indicating whether it was captured or whether it is empty for some other reason. [`std::backtrace::BacktraceStatus` enum](backtrace-status-enum.md).
- Open when working with `BacktraceFrame`, a single frame of a backtrace. [`std::backtrace::BacktraceFrame` struct](backtrace-frame-struct.md).
- Open when working with `Backtrace`, a captured OS thread stack backtrace. [`std::backtrace::Backtrace` struct](backtrace-struct.md).
- Open when recording a stack trace in an error, also when `RUST_BACKTRACE` is not set, or checking whether one was taken. [`Backtrace`: `capture`, `force_capture`, `disabled`, `status` and `frames`](backtrace-capture-status-and-frames.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
