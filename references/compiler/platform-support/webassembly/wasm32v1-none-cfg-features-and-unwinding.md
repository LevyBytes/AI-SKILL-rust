# `wasm32v1-none`: conditionally compiling code, WebAssembly features and unwinding

## Conditionally compiling code

It's recommended to conditionally compile code for this target with:

```text
#[cfg(all(target_family = "wasm", target_os = "none"))]
```

Note that there is no way to tell via `#[cfg]` whether code will be running on
the web or not.

## Enabled WebAssembly features

As noted above, _no WebAssembly proposals past 1.0_ are enabled on this target by default. Indeed, the entire point of this target is to have a way to compile for a stable "no post-1.0 proposals" subset of WebAssembly _on stable Rust_.

The [W3C WebAssembly Core 1.0 spec](https://www.w3.org/TR/wasm-core-1/) was adopted as a W3C recommendation in December 2019, and includes exactly one "post-MVP" proposal: the [Import/Export of Mutable Globals](https://github.com/WebAssembly/mutable-global) proposal.

All subsequent proposals are _disabled_ on this target by default, though they can be individually enabled by passing LLVM target-feature flags.

For reference sake, the set of proposals that LLVM supports at the time of writing, that this target _does not enable by default_, are listed here along with their LLVM target-feature flags:

* Post-1.0 proposals (integrated into the WebAssembly core 2.0 spec):
    * [Bulk memory](https://github.com/WebAssembly/spec/blob/main/proposals/bulk-memory-operations/Overview.md) - `+bulk-memory`
    * [Sign-extending operations](https://github.com/WebAssembly/spec/blob/main/proposals/sign-extension-ops/Overview.md) - `+sign-ext`
    * [Non-trapping fp-to-int operations](https://github.com/WebAssembly/spec/blob/main/proposals/nontrapping-float-to-int-conversion/Overview.md) - `+nontrapping-fptoint`
    * [Multi-value](https://github.com/WebAssembly/spec/blob/main/proposals/multi-value/Overview.md) - `+multivalue`
    * [Reference Types](https://github.com/WebAssembly/spec/blob/main/proposals/reference-types/Overview.md) - `+reference-types`
    * [Fixed-width SIMD](https://github.com/WebAssembly/spec/blob/main/proposals/simd/SIMD.md) - `+simd128`
* Post-2.0 proposals:
    * [Threads](https://github.com/webassembly/threads) (supported by atomics) - `+atomics`
    * [Exception handling](https://github.com/WebAssembly/exception-handling)  - `+exception-handling`
    * [Extended Constant Expressions](https://github.com/WebAssembly/extended-const)  - `+extended-const`
    * [Half Precision](https://github.com/WebAssembly/half-precision)  - `+half-precision`
    * [Multiple memories](https://github.com/WebAssembly/multi-memory)- `+multimemory`
    * [Relaxed SIMD](https://github.com/WebAssembly/relaxed-simd) - `+relaxed-simd`
    * [Tail call](https://github.com/WebAssembly/tail-call) - `+tail-call`

Additional proposals in the future are, of course, also not enabled by default.

## Unwinding

This target is compiled with `-Cpanic=abort` by default. Using `-Cpanic=unwind`
would require using the WebAssembly exception-handling proposal stabilized
mid-2025, and if that's desired then you most likely don't want to use this
target and instead want to use `wasm32-unknown-unknown` instead. It's unlikely
that this target will ever support unwinding with the precompiled artifacts
shipped through rustup. For documentation about using `-Zbuild-std` to enable
using `-Cpanic=unwind` see the [documentation of
`wasm32-unknown-unknown`](wasm32-unknown-unknown/unwinding.md).

Source: [`wasm32v1-none`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/wasm32v1-none.html#conditionally-compiling-code).
