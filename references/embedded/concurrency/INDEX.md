# Concurrency on microcontrollers

- Open when a single loop polls its inputs, and asking when that suffices. [Concurrency: No Concurrency](a-main-loop-without-concurrency.md).
- Open when a counter is changed by both an interrupt handler and the main loop. [Global Mutable Data in `static mut`](global-mutable-data.md).
- Open when a read and a write must not be separated by an interrupt. [Critical Sections with `interrupt::free`](critical-sections.md).
- Open when a counter should be updated without disabling interrupts, or the core lacks compare-and-swap. [Atomic Access with `AtomicUsize`](atomic-access.md).
- Open when unsafe access to a shared counter should live in one type that asks for a `CriticalSection`. [Abstractions, Send, and Sync: a safe counter type](abstractions-send-and-sync.md).
- Open when any shared value, not only a counter, needs protection from interrupts. [Mutexes: `Mutex<Cell<T>>` from `cortex-m`](mutexes.md).
- Open when `main` should configure a GPIO port and then hand it to a handler. [Sharing Peripherals: Sharing a peripheral through a `Mutex`](sharing-a-peripheral-through-a-mutex.md).
- Open when taking the value out of `Mutex<RefCell<Option<T>>>` with `borrow` and `as_ref`. [Using the shared peripheral in an interrupt](using-the-shared-peripheral-in-an-interrupt.md).
- Open when a framework or RTOS should replace hand-written locks. [RTIC, Embassy and Real Time Operating Systems](rtic-embassy-and-real-time-operating-systems.md).
- Open when disabling interrupts no longer protects data because a second core runs. [Multiple Cores](multiple-cores.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
