# The Embedded Rust Book

[Area overview](README.md).

- Open when preparing a machine and board for embedded Rust, or asking what `no_std` and the tools are for. [Introduction and setup](introduction/INDEX.md).
- Open when writing, building, emulating, flashing and debugging a first microcontroller program, then registers, panics and interrupts. [Getting Started](getting-started/INDEX.md).
- Open when accessing memory-mapped hardware safely: register structs, volatile reads and one owner per peripheral. [Peripherals](peripherals/INDEX.md).
- Open when the compiler should refuse wrong pin or peripheral configurations through types. [Static Guarantees](static-guarantees/INDEX.md).
- Open when main code and interrupt handlers share data, or choosing between critical sections, atomics, mutexes and frameworks. [Concurrency on microcontrollers](concurrency/INDEX.md).
- Open when a `no_std` program needs vectors, strings or maps. [Collections without the standard library](collections/INDEX.md).
- Open when writing or reviewing a hardware abstraction layer crate. [HAL Design Patterns](design-patterns/INDEX.md).
- Open when bringing C habits such as `#ifdef`, macros, `volatile` or packed structs to Rust. [Tips for embedded C developers](tips-for-embedded-c-developers/INDEX.md).
- Open when an embedded project mixes C or C++ with Rust in either direction. [Interoperability with C](interoperability/INDEX.md).
- Open when choosing optimization levels for size or speed, or calling math functions without `std`. [Optimization and math on embedded targets](optimization-and-math/INDEX.md).
- Open when a driver should run on microcontrollers of several vendors, or choosing between HAL implementations, drivers and applications. [Portability with `embedded-hal`](portability.md).
- Open when an abbreviation such as BSP, PAC, SVD or USART needs its meaning. [Appendix A: Glossary](appendix-a-glossary.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
