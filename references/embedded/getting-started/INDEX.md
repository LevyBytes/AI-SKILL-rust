# Getting Started

- Open when an embedded program should run in an emulator, without a board. [Running and debugging on QEMU](qemu-emulation/INDEX.md).
- Open when a program should be flashed to real hardware and debugged there. [Running on the discovery board](discovery-board/INDEX.md).
- Open when choosing between a micro-architecture crate, a PAC, a HAL and a board crate. [Memory Mapped Registers: levels of hardware crates and the Board Crate](layers-of-hardware-crates.md).
- Open when the core's timer should count without a vendor crate. [Micro-architecture crate `cortex-m` and SysTick](micro-architecture-crate.md).
- Open when calling `read()`, `write(|w| ...)` or `modify` on a register from `svd2rust`. [Using a Peripheral Access Crate (PAC): reading, writing and modifying registers](using-a-peripheral-access-crate-pac.md).
- Open when a serial port should be configured from typed clocks and pins. [Using a HAL crate with `constrain()` and `split()`](using-a-hal-crate.md).
- Open when log messages should reach the debugger's console, and asking why that is slow. [Printing to the host with semihosting: `hprintln!`](printing-to-the-host-with-semihosting.md).
- Open when choosing what a microcontroller does on a panic, by build profile. [Panicking with `panic-halt`, `panic-itm` and other crates](panicking.md).
- Open when seeing the message that an invalid array access prints on the host. [An example of a panic with `panic-semihosting`](a-panic-from-an-out-of-bounds-index.md).
- Open when a `no_std` test in the emulator should end with a failure status. [Exiting QEMU from a panic](exiting-qemu-from-a-panic.md).
- Open when a `SysTick` function should run every second. [Exceptions: declaring a handler with `#[exception]`, and a complete example](exceptions-and-the-systick-handler.md).
- Open when an exception without a handler ends in an endless loop. [The default exception handler `DefaultHandler`](the-default-exception-handler.md).
- Open when a program reads an invalid address and the `ExceptionFrame` should be printed. [The hard fault handler `HardFault`](the-hard-fault-handler.md).
- Open when a timer or pin of the vendor's chip should call a function, or priorities must be set. [Interrupts with `#[interrupt]`](interrupts.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
