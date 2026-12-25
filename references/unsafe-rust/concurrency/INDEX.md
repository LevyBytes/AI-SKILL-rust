# Concurrency and Parallelism

- Open when asking whether threads and async belong to Rust or to libraries. [Concurrency and Parallelism: what the language itself provides](concurrency-and-parallelism.md).
- Open when safe Rust compiles code whose result still depends on timing. [Data Races and Race Conditions](data-races-and-race-conditions.md).
- Open when asking which types lack the two traits and when `unsafe impl` is correct. [Send and Sync](send-and-sync.md).
- Open when building a `Box`-like type on `posix_memalign` before judging its thread safety. [Example: a `Carton` type with its own allocation](a-carton-type-with-its-own-allocation.md).
- Open when arguing step by step that a pointer type may move between threads. [Deciding whether `Carton` is `Send` and `Sync`](deciding-whether-carton-is-send-and-sync.md).
- Open when asking which memory model governs atomic operations and why it is hard. [Atomics: the C++20 memory model in Rust](atomics.md).
- Open when code runs in another order than it was written, or behaves differently on Arm and x86. [Compiler Reordering and Hardware Reordering](compiler-and-hardware-reordering.md).
- Open when asking why ordinary reads and writes cannot synchronize threads. [Data Accesses compared with atomic accesses](data-accesses.md).
- Open when picking an `Ordering` for a lock, a counter or a flag. [Sequentially Consistent, Acquire-Release and Relaxed orderings](choosing-an-atomic-ordering.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
