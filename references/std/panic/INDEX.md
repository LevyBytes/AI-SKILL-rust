# `std::panic` module

- Open when panicking with a value of any type instead of a message. [`std::panic::panic_any` function](panic-any-function.md).
- Open when a panic must be stopped at a boundary, such as a foreign function interface, and turned into a `Result`. [`std::panic::catch_unwind` function](catch-unwind-function.md).
- Open when passing on a panic that was caught before, without printing its message again. [`std::panic::resume_unwind` function](resume-unwind-function.md).
- Open when logging or silencing panic messages, or restoring the default output afterwards. [`std::panic::set_hook` and `take_hook`](set-hook-and-take-hook.md).
- Open when adding behavior to panic output while still calling the previous hook. [`std::panic::update_hook` function](update-hook-function.md).
- Open when a program should turn the stack trace of its panics on, off or to full without `RUST_BACKTRACE`. [`std::panic::BacktraceStyle`, `set_backtrace_style` and `get_backtrace_style`](backtrace-style.md).
- Open when a child process after `fork` must neither unwind nor allocate when it panics. [`std::panic::always_abort` function](always-abort-function.md).
- Open when choosing what to use from `std::panic`: panic support in the standard library. [`std::panic` module](panic-module.md).
- Open when old hook code names `PanicInfo` and the compiler reports it as deprecated. [`std::panic::PanicInfo` type alias](panic-info-alias.md).
- Open when working with `PanicHookInfo`, a struct providing information about a panic. [`std::panic::PanicHookInfo` struct, with its methods](panic-hook-info-struct/INDEX.md).
- Open when an item of `std::panic` is not listed here because `core` defines it, such as `core::panic::PanicInfo`, `std::panic::AssertUnwindSafe` and `std::panic::abort_on_unwind`. [`core::panic`](../../core/panic/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
