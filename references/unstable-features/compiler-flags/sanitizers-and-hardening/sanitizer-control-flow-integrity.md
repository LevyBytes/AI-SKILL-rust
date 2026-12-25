# `-Z sanitizer` compiler flag: ControlFlowIntegrity and KernelControlFlowIntegrity

## ControlFlowIntegrity

The LLVM CFI support in the Rust compiler provides forward-edge control flow
protection for both Rust-compiled code only and for C or C++ and Rust -compiled
code mixed-language binaries, also known as “mixed binaries” (i.e., for when C
or C++ and Rust -compiled code share the same virtual address space), by
aggregating function pointers in groups identified by their return and parameter
types.

LLVM CFI can be enabled with `-Zsanitizer=cfi` and requires LTO (i.e.,
`-Clinker-plugin-lto` or `-Clto`). Cross-language LLVM CFI can be enabled with
`-Zsanitizer=cfi`, and requires the `-Zsanitizer-cfi-normalize-integers` option
to be used with Clang `-fsanitize-cfi-icall-experimental-normalize-integers`
option for cross-language LLVM CFI support, and proper (i.e., non-rustc) LTO
(i.e., `-Clinker-plugin-lto`).

It is recommended to rebuild the standard library with CFI enabled by using the
Cargo build-std feature (i.e., `-Zbuild-std`) when enabling CFI.

See the [Clang ControlFlowIntegrity documentation](https://clang.llvm.org/docs/ControlFlowIntegrity.html) for more details.

## KernelControlFlowIntegrity

The LLVM Kernel Control Flow Integrity (CFI) support to the Rust compiler
initially provides forward-edge control flow protection for operating systems
kernels for Rust-compiled code only by aggregating function pointers in groups
identified by their return and parameter types. (See [LLVM commit cff5bef "KCFI
sanitizer"](https://github.com/llvm/llvm-project/commit/cff5bef948c91e4919de8a5fb9765e0edc13f3de).)

Forward-edge control flow protection for C or C++ and Rust -compiled code "mixed
binaries" (i.e., for when C or C++ and Rust -compiled code share the same
virtual address space) will be provided in later work by defining and using
compatible type identifiers (see Type metadata in the design document in the
tracking issue [#89653](https://github.com/rust-lang/rust/issues/89653)).

LLVM KCFI can be enabled with `-Zsanitizer=kcfi`.

LLVM KCFI is supported on the following targets:

* `aarch64-linux-android`
* `aarch64-unknown-linux-gnu`
* `x86_64-linux-android`
* `x86_64-unknown-linux-gnu`

See the [Clang KernelControlFlowIntegrity documentation](https://clang.llvm.org/docs/ControlFlowIntegrity.html#fsanitize-kcfi) for more
details.

## Divergence from the Rust ABI

There are some caveats to [the ABI-compatibility rules for Rust-to-Rust
calls](../../../core/primitive-types/fn-type/abi-compatibility.md#abi-compatibility) due to how the CFI sanitizer is implemented. CFI is a tool
that can be used to validate that dynamic function calls respect the ABI, but
due to its C/C++ origins, it disagrees with the above documented guarantees in
a few ways, see below. As CFI is unstable, the details may change in the
future.

When running the CFI sanitizer, pointer types are only ABI-compatible if the
target type and mutability is the same. This means that `*mut String` and `*mut i32` are incompatible when using CFI. It also means that `*mut i32` is
incompatible with `*const i32`. The `NonNull<_>` and `Box<_>` pointer types are
currently considered immutable under CFI. For non-primitive target types, CFI
uses the name of the type for its compatibility check.

When not using the `-Zsanitizer-cfi-normalize-integers` flag, the CFI sanitizer
further restricts the rules by considering `usize`/`isize` incompatible with
the `uN`/`iN` integer type of the same size.

Unlike other cases where the function ABI is violated, function calls that
violate the CFI-specific ABI-compatibility rules are not undefined behavior.
They are guaranteed to either function correctly, or to crash the program.

This section only covers cases where CFI disagrees with the ABI-compatibility
rules for Rust-to-Rust calls. It is not meant to be a complete explanation of
how CFI works, and details important for C-to-Rust or Rust-to-C calls are
omitted.

Source: [`sanitizer`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/sanitizer.html).
