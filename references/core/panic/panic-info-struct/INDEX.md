# `core::panic::PanicInfo` struct and its methods

- Open when writing a function marked `#[panic_handler]`. [`core::panic::PanicInfo` struct and the `core::panic` module](panic-info-struct.md).
- Open when a `#[panic_handler]` prints the text of the panic or reads it as a plain string. [`PanicInfo`: `message`, the `PanicMessage` type and deprecated `payload`](message-payload-and-panic-message.md).
- Open when a `#[panic_handler]` prints the file and line of the failure. [`PanicInfo`: `location`](location.md).
- Open when a `#[panic_handler]` decides between unwinding and aborting, as after a panic out of a destructor. [`PanicInfo`: `can_unwind`](can-unwind.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
