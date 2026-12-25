# The Rustonomicon

[Area overview](README.md).

- Open when asking what `unsafe` means, which actions count as undefined behavior, or how a module keeps unsafe code sound. [Meet Safe and Unsafe](meet-safe-and-unsafe/INDEX.md).
- Open when needing a type's size, alignment, padding or enum layout, or choosing a `repr` attribute. [Data Representation in Rust](data-layout/INDEX.md).
- Open when needing the exact rules of aliasing, lifetimes, variance, drop checking or `PhantomData`. [Ownership and Lifetimes](ownership/INDEX.md).
- Open when converting types by coercion, the dot operator, `as` or `transmute`. [Type Conversions](type-conversions/INDEX.md).
- Open when initializing variables late, writing arrays through `MaybeUninit`, or asking when a value is dropped. [Working With Uninitialized Memory](uninitialized-memory/INDEX.md).
- Open when writing constructors, destructors or proxy types, or a leaked value must stay harmless. [Ownership Based Resource Management (OBRM)](ownership-based-resource-management/INDEX.md).
- Open when unsafe code may panic halfway, or asking what a panic leaves behind. [Unwinding](unwinding/INDEX.md).
- Open when implementing `Send` and `Sync` by hand, choosing atomic orderings, or telling data races from race conditions. [Concurrency and Parallelism](concurrency/INDEX.md).
- Open when writing a growable array from raw allocation, with iterators, `Drain` and zero-sized types. [Example: Implementing Vec](implementing-vec/INDEX.md).
- Open when writing an atomically reference-counted pointer, with its clone, drop and memory orderings. [Implementing Arc and Mutex](implementing-arc-and-mutex/INDEX.md).
- Open when calling C from Rust or Rust from C, handling callbacks, linking, nullable pointers, unwinding or opaque types. [Foreign Function Interface](ffi/INDEX.md).
- Open when asking what the unsafe Rust book covers and which text wins where it disagrees with the Reference. [The Rustonomicon: scope and prerequisites](the-rustonomicon.md).
- Open when building a binary without the standard library, with its own entry point, `eh_personality` and compiler builtins. [Beneath `std`: `#![no_std]` executables with `libc`](beneath-std.md).
- Open when a `#![no_std]` program does not link until it says what a panic does. [`#[panic_handler]`](panic-handler.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
