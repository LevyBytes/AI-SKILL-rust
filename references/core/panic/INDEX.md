# `std::panic` in `core`: `PanicInfo`, `Location` and unwind safety

- Open when a `#[panic_handler]` reads the message and location of a panic. [`core::panic::PanicInfo` struct and its methods](panic-info-struct/INDEX.md).
- Open when a function or panic hook reports a file, line and column. [`std::panic::Location` struct and its methods](location-struct/INDEX.md).
- Open when `catch_unwind` rejects a closure because a captured type may be left in a broken state. [`std::panic`: `UnwindSafe` and `RefUnwindSafe`](unwind-safe-and-ref-unwind-safe.md).
- Open when a captured `&mut` or other variable is known to be fine after a caught panic and the compiler should accept it. [`std::panic::AssertUnwindSafe` struct](assert-unwind-safe-struct.md).
- Open when a panic inside a closure must end the process instead of leaving broken state. [`std::panic::abort_on_unwind` function](abort-on-unwind-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
