# Sanitizers support: the available sanitizers and `-Z sanitizer`

The rustc compiler contains support for following sanitizers:

* [AddressSanitizer](https://clang.llvm.org/docs/AddressSanitizer.html) a faster memory error detector.
  Can detect out-of-bounds access to heap, stack, and globals, use after free, use
  after return, double free, invalid free, memory leaks.
* [ControlFlowIntegrity](https://clang.llvm.org/docs/ControlFlowIntegrity.html) LLVM Control Flow Integrity (CFI) provides
  forward-edge control flow protection.
* [Hardware-assisted AddressSanitizer](https://clang.llvm.org/docs/HardwareAssistedAddressSanitizerDesign.html)  a tool similar to
  AddressSanitizer but based on partial hardware assistance.
* [KernelControlFlowIntegrity](https://clang.llvm.org/docs/ControlFlowIntegrity.html#fsanitize-kcfi) LLVM Kernel Control Flow Integrity
  (KCFI) provides forward-edge control flow protection for operating systems kernels.
* [LeakSanitizer](https://clang.llvm.org/docs/LeakSanitizer.html) a run-time memory leak detector.
* [MemorySanitizer](https://clang.llvm.org/docs/MemorySanitizer.html) a detector of uninitialized reads.
* [ThreadSanitizer](https://clang.llvm.org/docs/ThreadSanitizer.html) a fast data race detector.

## How to use the sanitizers?

To enable a sanitizer compile with `-Z sanitizer=...` option, where value is one
of `address`, `cfi`, `hwaddress`, `kcfi`, `leak`, `memory` or `thread`.
For more details on how to use sanitizers,
please refer to the sanitizer flag in [The Unstable Book](../../../unstable-features/the-unstable-book.md).

## Additional Information

* [Sanitizers project page](https://github.com/google/sanitizers/wiki/)
* [AddressSanitizer in Clang](https://clang.llvm.org/docs/AddressSanitizer.html)
* [ControlFlowIntegrity in Clang](https://clang.llvm.org/docs/ControlFlowIntegrity.html)
* [Hardware-assisted AddressSanitizer](https://clang.llvm.org/docs/HardwareAssistedAddressSanitizerDesign.html)
* [KernelControlFlowIntegrity in Clang](https://clang.llvm.org/docs/ControlFlowIntegrity.html#fsanitize-kcfi)
* [LeakSanitizer in Clang](https://clang.llvm.org/docs/LeakSanitizer.html)
* [MemorySanitizer in Clang](https://clang.llvm.org/docs/MemorySanitizer.html)
* [ThreadSanitizer in Clang](https://clang.llvm.org/docs/ThreadSanitizer.html)

Source: [`sanitizers`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/sanitizers.md).
