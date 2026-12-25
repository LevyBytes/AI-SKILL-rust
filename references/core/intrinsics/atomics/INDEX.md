# Atomic intrinsics

- Open when an atomic intrinsic needs its const ordering parameter: relaxed, acquire, release or sequentially consistent. [`std::intrinsics::AtomicOrdering` enum](atomic-ordering-enum.md).
- Open when an intrinsic must store only if the value is still the expected one, and the strong or the spuriously failing form has to be picked. [Atomic intrinsics: compare and exchange with `atomic_cxchg` and `atomic_cxchgweak`](atomic-cxchg-and-atomic-cxchgweak.md).
- Open when an intrinsic must read a shared value atomically with a chosen ordering, or the stable `load` it backs is being traced. [`std::intrinsics::atomic_load`: atomic read](atomic-load-function.md).
- Open when an intrinsic must write a shared value atomically without needing the old one. [`std::intrinsics::atomic_store`: atomic write](atomic-store-function.md).
- Open when an intrinsic must replace a shared value and get back what was there before. [`std::intrinsics::atomic_xchg`: atomic swap](atomic-xchg-function.md).
- Open when an intrinsic must increment or decrement a shared integer or pointer and return the previous value. [Atomic intrinsics: fetch-and-add with `atomic_xadd` and `atomic_xsub`](atomic-xadd-and-atomic-xsub.md).
- Open when an intrinsic must set, clear or flip bits of a shared integer and return the previous value. [Atomic intrinsics: bitwise updates with `atomic_and`, `atomic_nand`, `atomic_or` and `atomic_xor`](atomic-and-nand-or-and-xor.md).
- Open when an intrinsic must keep the larger or smaller of a shared integer and an operand, with signed or unsigned comparison. [Atomic intrinsics: `atomic_max`, `atomic_min`, `atomic_umax` and `atomic_umin`](atomic-max-min-umax-and-umin.md).
- Open when a fence is needed without an access to a value, between threads or for synchronization within a single thread. [Atomic intrinsics: fences with `atomic_fence` and `atomic_singlethreadfence`](atomic-fence-and-atomic-singlethreadfence.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
