# Peripherals

- Open when asking how a microcontroller places peripherals in the same address space as its memory. [Peripherals: What are they, and memory mapped addresses](peripherals.md).
- Open when a `#[repr(C)]` struct should overlay the SysTick block at `0xE000_E010`. [A First Attempt: The Registers and The C Approach](registers-as-a-c-struct.md).
- Open when the compiler removes or merges reads and writes to hardware. [Volatile Accesses to registers](volatile-accesses.md).
- Open when unsafe register access should be hidden behind methods with `&mut self`. [The Rusty Wrapper around a register block](the-rusty-wrapper.md).
- Open when deciding who may read and who may write a peripheral. [Mutable Global State: rules for sharing hardware](mutable-global-state.md).
- Open when a `static mut` would let any code change hardware, and one owner is wanted instead. [Singletons: handing out each peripheral once with `take`](singletons.md).
- Open when a crate should create the only instance for you. [Existing library support: `singleton!()` and `cortex-m-rtic`](existing-library-support.md).
- Open when a function signature should show whether it reads, changes or ignores the hardware. [But why? Treat your hardware like data](treat-your-hardware-like-data.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
