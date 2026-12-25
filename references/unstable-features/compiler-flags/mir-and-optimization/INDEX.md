# Unstable flags: MIR, code generation and calling conventions

- Open when compiling with Cranelift or GCC, or checking or steering what LLVM receives. [`-Z` flags for the code generator: `codegen-backend`, `no-parallel-llvm`, `codegen-source-order`, `lint-llvm-ir`, `llvm-module-flag`, `llvm-writable` and `force-intrinsic-fallback`](codegen-backend-and-llvm-flags.md).
- Open when a `-C` option rejects a value without `-Z unstable-options`, such as a `linker-flavor` for eBPF, NVPTX or LLD. [Unstable codegen options](unstable-codegen-options.md).
- Open when unused trait object methods should be removed from a binary, or dynamic libraries should take part in LTO. [`-Z virtual-function-elimination` and `-Z dylib-lto`: more from link-time optimization](virtual-function-elimination-and-dylib-lto.md).
- Open when a huge dependency of which little is used takes long to compile, or MIR optimizations with known bugs are tested. [`-Z hint-mostly-unused` and `-Z unsound-mir-opts`: which functions and passes run](hint-mostly-unused-and-unsound-mir-opts.md).
- Open when testing that code does not rely on the order of fields, or placing functions and data at chosen alignments or in special sections. [`-Z randomize-layout`, `-Z min-function-alignment`, `-Z large-data-threshold` and `-Z small-data-threshold`](layout-alignment-and-data-thresholds.md).
- Open when code must match the argument passing of a 32-bit x86 kernel or of a WebAssembly toolchain, or thread-local storage needs another model. [`-Z regparm`, `-Z reg-struct-return`, `-Z wasm-c-abi` and `-Z tls-model`](calling-convention-and-tls-model-flags.md).
- Open when nightly code differentiates functions with Enzyme or runs loops on a GPU. [`-Z autodiff` and `-Z offload`: derivatives and GPU code](autodiff-and-offload-flags.md).
- Open when a nightly build needs a `-Z` flag for MIR, inlining and LLVM code generation, for example `-Z always-encode-mir`, `-Z maximal-hir-to-mir-coverage` and `-Z verify-llvm-ir`. [Unstable compiler flags: MIR, inlining and LLVM code generation](mir-and-optimization-flags.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
