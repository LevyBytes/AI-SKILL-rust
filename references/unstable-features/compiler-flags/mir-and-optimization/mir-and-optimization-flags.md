# Unstable compiler flags: MIR, inlining and LLVM code generation

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Flag | What it does | Tracking issue |
| --- | --- | --- |
| `-Z always-encode-mir` | encode MIR of all functions into the crate metadata (default: no) | none |
| `-Z autodiff-post-passes` | set llvm passes to run after enzyme (no passes run when it is empty) | none |
| `-Z box-noalias` | emit noalias metadata for box (default: yes) | none |
| `-Z codegen-emit-retag` | emit retag function calls in generated code | none |
| `-Z cross-crate-inline-threshold` | threshold to allow cross crate inlining of functions | none |
| `-Z flatten-format-args` | flatten nested format\_args!() and literals into a simplified format\_args!() call (default: yes) | none |
| `-Z inline-llvm` | enable LLVM inlining (default: yes) | none |
| `-Z inline-mir` | enable MIR inlining (default: no) | none |
| `-Z inline-mir-forwarder-threshold` | inlining threshold when the caller is a simple forwarding function (default: 30) | none |
| `-Z inline-mir-hint-threshold` | inlining threshold for functions with inline hint (default: 100) | none |
| `-Z inline-mir-preserve-debug` | when MIR inlining, whether to preserve debug info for callee variables (default: preserve for debuginfo != None, otherwise remove) | none |
| `-Z inline-mir-threshold` | a default MIR inlining threshold (default: 50) | none |
| `-Z layout-seed` | seed layout randomization | none |
| `-Z lint-mir` | lint MIR before and after each transformation | none |
| `-Z llvm-plugins` | a list LLVM plugins to enable (space separated) | none |
| `-Z llvm-target-feature` | enable/disable LLVM-level target features. This feature is unsafe and can cause ABI issues and compiler crashes, because LLVM does not support all target feature combinations. | none |
| `-Z maximal-hir-to-mir-coverage` | save as much information as possible about the correspondence between MIR and HIR as source scopes (default: no) | none |
| `-Z merge-functions` | control the operation of the MergeFunctions LLVM pass, taking the same values as the target option of the same name | none |
| `-Z mir-enable-passes` | use like `-Zmir-enable-passes=+DestinationPropagation,-InstSimplify`. Forces the specified passes to be enabled, overriding all other checks. In particular, this will enable unsound (known-buggy and hence usually disabled) passes without further warning! Passes that are not specified are enabled or disabled by other flags as usual. | none |
| `-Z mir-opt-bisect-limit` | limit the number of MIR optimization pass executions (global across all bodies). Pass executions after this limit are skipped and reported. (default: no limit) | none |
| `-Z mir-opt-level` | MIR optimization level (0-4; default: 1 in non optimized builds and 2 in optimized builds) | none |
| `-Z mir-strip-debuginfo` | Whether to remove some of the MIR debug info from methods. Default: None | none |
| `-Z no-codegen` | run all passes except codegen; no output | none |
| `-Z no-trait-vptr` | disable generation of trait vptr in vtable for upcasting | none |
| `-Z precise-enum-drop-elaboration` | use a more precise version of drop elaboration for matches on enums (default: yes). This results in better codegen, but has caused miscompilations on some tier 2 platforms. See #77382 and #74551. | none |
| `-Z share-generics` | make the current crate share its generic instantiations | none |
| `-Z split-lto-unit` | enable LTO unit splitting (default: no) | none |
| `-Z thinlto` | enable ThinLTO when possible | none |
| `-Z tune-cpu` | select processor to schedule for (`rustc --print target-cpus` for details) | none |
| `-Z uninit-const-chunk-threshold` | allow generating const initializers with mixed init/uninit chunks, and set the maximum number of chunks for which this is allowed (default: 16) | none |
| `-Z unleash-the-miri-inside-of-you` | take the brakes off const evaluation. NOTE: this is unsound (default: no) | none |
| `-Z validate-mir` | validate MIR after each transformation | none |
| `-Z verify-llvm-ir` | verify LLVM IR (default: no) | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags.html), generated from source.
