# `-Z sanitizer` compiler flag: which sanitizers exist

Sanitizers are tools that help detect and prevent various types of bugs and
vulnerabilities in software. They are available in compilers and work by
instrumenting the code to add additional runtime checks. While they provide
powerful tools for identifying bugs or security issues, it's important to note
that using sanitizers can introduce runtime overhead and might not catch all
possible issues. Therefore, they are typically used alongside other best
practices in software development, such as testing and fuzzing, to ensure the
highest level of software quality and security.

The tracking issues for this feature are:

* [#39699](https://github.com/rust-lang/rust/issues/39699).
* [#89653](https://github.com/rust-lang/rust/issues/89653).

This feature allows for use of one of following sanitizers:

* Those intended for testing or fuzzing (but not production use):
  * [AddressSanitizer](sanitizer-address-sanitizer.md#addresssanitizer) a fast memory error detector.
  * [HWAddressSanitizer](sanitizer-hwaddress-sanitizer.md#hwaddresssanitizer) a memory error detector similar to
    AddressSanitizer, but based on partial hardware assistance.
  * [KernelHWAddressSanitizer](sanitizer-hwaddress-sanitizer.md#kernelhwaddresssanitizer) variant of
    HWAddressSanitizer that is designed for bare metal environments.
  * [LeakSanitizer](sanitizer-leak-sanitizer.md) a run-time memory leak detector.
  * [MemorySanitizer](sanitizer-memory-sanitizer.md) a detector of uninitialized reads.
  * [RealtimeSanitizer](sanitizer-realtime-sanitizer.md) a detector of calls to function with
    non-deterministic execution time in realtime contexts.
  * [ThreadSanitizer](sanitizer-thread-sanitizer.md) a fast data race detector.

* Those that apart from testing, may be used in production:
  * [ControlFlowIntegrity](sanitizer-control-flow-integrity.md#controlflowintegrity) LLVM Control Flow Integrity
    (CFI) provides forward-edge control flow protection.
  * [DataFlowSanitizer](sanitizer-data-flow-sanitizer.md) a generic dynamic data flow analysis
    framework.
  * [KernelControlFlowIntegrity](sanitizer-control-flow-integrity.md#kernelcontrolflowintegrity) LLVM Kernel
    Control Flow Integrity (KCFI) provides forward-edge control flow protection
    for operating systems kernels.
  * [MemTagSanitizer](sanitizer-mem-tag-sanitizer.md) fast memory error detector based on
    Armv8.5-A Memory Tagging Extension.
  * [SafeStack](sanitizer-safe-stack-and-shadow-call-stack.md#safestack) provides backward-edge control flow protection by
    separating the stack into safe and unsafe regions.
  * [ShadowCallStack](sanitizer-safe-stack-and-shadow-call-stack.md#shadowcallstack) provides backward-edge control flow
    protection (aarch64 only).

To enable a sanitizer compile with `-Zsanitizer=address`, `-Zsanitizer=cfi`,
`-Zsanitizer=dataflow`,`-Zsanitizer=hwaddress`, `-Zsanitizer=leak`,
`-Zsanitizer=memory`, `-Zsanitizer=memtag`, `-Zsanitizer=realtime`,
`-Zsanitizer=shadow-call-stack` or `-Zsanitizer=thread`. You might also need the
`--target` and `build-std` flags. If you're working with other languages that are also
instrumented with sanitizers, you might need the `external-clangrt` flag. See
the section on [working with other languages](sanitizer-builds-with-std-c-libraries-and-build-scripts.md#working-with-other-languages).

Example:

```shell
$ RUSTFLAGS=-Zsanitizer=address cargo build -Zbuild-std --target x86_64-unknown-linux-gnu
```

Additional options for sanitizers can be passed to LLVM command line argument
processor via LLVM arguments using `llvm-args` codegen option (e.g.,
`-Cllvm-args=-dfsan-combine-pointer-labels-on-load=false`). See the sanitizer
documentation for more information about additional options.

## Additional Information

* [Sanitizers project page](https://github.com/google/sanitizers/wiki/)
* [AddressSanitizer in Clang](https://clang.llvm.org/docs/AddressSanitizer.html)
* [ControlFlowIntegrity in Clang](https://clang.llvm.org/docs/ControlFlowIntegrity.html)
* [DataFlowSanitizer in Clang](https://clang.llvm.org/docs/DataFlowSanitizer.html)
* [HWAddressSanitizer in Clang](https://clang.llvm.org/docs/HardwareAssistedAddressSanitizerDesign.html)
* [Linux Kernel's KernelAddressSanitizer documentation](https://www.kernel.org/doc/html/latest/dev-tools/kasan.html)
* [LeakSanitizer in Clang](https://clang.llvm.org/docs/LeakSanitizer.html)
* [MemorySanitizer in Clang](https://clang.llvm.org/docs/MemorySanitizer.html)
* [MemTagSanitizer in LLVM](https://llvm.org/docs/MemTagSanitizer.html)
* [ThreadSanitizer in Clang](https://clang.llvm.org/docs/ThreadSanitizer.html)
* [RealtimeSanitizer in Clang](https://clang.llvm.org/docs/RealtimeSanitizer.html)

Source: [`sanitizer`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/sanitizer.html).
