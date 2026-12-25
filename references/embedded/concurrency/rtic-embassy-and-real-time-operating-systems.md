# RTIC, Embassy and Real Time Operating Systems

## RTIC

One alternative is the [RTIC framework](https://rtic.rs/2/book/en), short for Real Time Interrupt-driven Concurrency. It
enforces static priorities and tracks accesses to `static mut` variables
("resources") to statically ensure that shared resources are always accessed
safely, without requiring the overhead of always entering critical sections and
using reference counting (as in `RefCell`). This has a number of advantages such
as guaranteeing no deadlocks and giving extremely low time and memory overhead.

RTIC comes with as asynchronous executor, so your software tasks are `async` functions where
you can use `async` APIs in addition to regular synchronous APIs.

The framework also includes other features like message passing, which reduces
the need for explicit shared state, and the ability to schedule tasks to run at
a given time, which can be used to implement periodic tasks.
Check out [the documentation](https://rtic.rs) for more information!

## Embassy

Embassy is an ecosystem of libraries which focus on using the `async` / `await` syntax
included in Rust for concurrency. The core of embassy is its [asynchronous executor](https://docs.rs/embassy-executor/latest/embassy_executor/)
which supports most common MCU architectures.

embassy also takes a battery-included approach and offers many other components, for example:

- [Time library](https://docs.rs/embassy-time/latest/embassy_time/)
- Various HAL libraries which also provide the time library support.
- [embassy-sync](https://docs.embassy.dev/embassy-sync/git/default/index.html) for synchronization primitives

You can check the [website](https://embassy.dev/) and the [book](https://embassy.dev/book/) for more
information.

## Real Time Operating Systems

Another common model for embedded concurrency is the real-time operating system
(RTOS). While currently less well explored in Rust, they are widely used in
traditional embedded development. Open source examples include [FreeRTOS](https://freertos.org/) and
[ChibiOS](http://chibios.org/). These RTOSs provide support for running multiple application threads
which the CPU swaps between, either when the threads yield control (called
cooperative multitasking) or based on a regular timer or interrupts (preemptive
multitasking). The RTOS typically provide mutexes and other synchronisation
primitives, and often interoperate with hardware features such as DMA engines.

At the time of writing, there are not many Rust RTOS examples to point to,
but it's an interesting area so watch this space!

Source: [`concurrency`](https://doc.rust-lang.org/1.100.1/embedded-book/concurrency/index.html#rtic). CC BY-SA 4.0, split and reformatted.
