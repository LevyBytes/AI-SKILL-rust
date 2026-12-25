# The `panic_handler` attribute

r[panic.panic_handler]

r[panic.panic_handler.intro]
The *`panic_handler` attribute* can be applied to a function to define the behavior of panics.

r[panic.panic_handler.allowed-positions]
The `panic_handler` attribute can only be applied to a function with signature `fn(&PanicInfo) -> !`.

> [!NOTE]
> The [`PanicInfo`](../../core/panic/panic-info-struct/panic-info-struct.md) struct contains information about the location of the panic.

r[panic.panic_handler.unique]
There must be a single `panic_handler` function in the dependency graph.

Below is shown a `panic_handler` function that logs the panic message and then halts the thread.

```rust,ignore
#![no_std]

use core::fmt::{self, Write};
use core::panic::PanicInfo;

struct Sink {
    // ..
#    _0: (),
}
#
# impl Sink {
#     fn new() -> Sink { Sink { _0: () }}
# }
#
# impl fmt::Write for Sink {
#     fn write_str(&mut self, _: &str) -> fmt::Result { Ok(()) }
# }

#[panic_handler]
fn panic(info: &PanicInfo) -> ! {
    let mut sink = Sink::new();

    // logs "panicked at '$reason', src/main.rs:27:4" to some `sink`
    let _ = writeln!(sink, "{}", info);

    loop {}
}
```

## Standard behavior

r[panic.panic_handler.std]

r[panic.panic_handler.std.kinds]
`std` provides two different panic handlers:

* `unwind` --- unwinds the stack and is potentially recoverable.
* `abort` ---- aborts the process and is non-recoverable.

Not all targets may provide the `unwind` handler.

> [!NOTE]
> The panic handler used when linking with `std` can be set with the [`-C panic`](../../compiler/command-line-arguments/codegen-options/panic-unwind-tables-and-frame-pointers.md#panic) CLI flag. The default for most targets is `unwind`.
>
> The standard library's panic behavior can be modified at runtime with the [`std::panic::set_hook`](../../std/panic/set-hook-and-take-hook.md) function.

r[panic.panic_handler.std.no_std]
Linking a [`no_std`](../names/preludes/extern-prelude-and-no-std.md#the-no_std-attribute) binary, dylib, cdylib, or staticlib will require specifying your own panic handler.

Source: [`panic`](https://doc.rust-lang.org/1.100.1/reference/panic.html#the-panic_handler-attribute).
