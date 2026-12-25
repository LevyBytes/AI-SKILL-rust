# `std::sync`: out-of-order execution and memory fences

## Out-of-order execution

Instructions can execute in a different order from the one we define, due to
various reasons:

- The **compiler** reordering instructions: If the compiler can issue an
  instruction at an earlier point, it will try to do so. For example, it
  might hoist memory loads at the top of a code block, so that the CPU can
  start [prefetching](https://en.wikipedia.org/wiki/Cache_prefetching) the values from memory.

  In single-threaded scenarios, this can cause issues when writing
  signal handlers or certain kinds of low-level code.
  Use [compiler fences](../../core/sync/atomic/compiler-fence-function.md) to prevent this reordering.

- A **single processor** executing instructions [out-of-order](https://en.wikipedia.org/wiki/Out-of-order_execution):
  Modern CPUs are capable of [superscalar](https://en.wikipedia.org/wiki/Superscalar_processor) execution,
  i.e., multiple instructions might be executing at the same time,
  even though the machine code describes a sequential process.

  This kind of reordering is handled transparently by the CPU.

- A **multiprocessor** system executing multiple hardware threads
  at the same time: In multi-threaded scenarios, you can use two
  kinds of primitives to deal with synchronization:
  - [memory fences](../../core/sync/atomic/fence-function.md) to ensure memory accesses are made visible to
  other CPUs in the right order.
  - [atomic operations](../../core/sync/atomic/atomic-module.md) to ensure simultaneous access to the same
  memory location doesn't lead to undefined behavior.

Source: [`sync`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mod.rs).
