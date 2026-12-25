# `wasm32-wasip3`: maintainers, requirements and runtimes

## `wasm32-wasip3`

**Tier: 2**

The `wasm32-wasip3` target is the next stage of evolution of the
[`wasm32-wasip2`](../wasm32-wasip2.md) target. The `wasm32-wasip3` target enables
the Rust standard library to use WASIp3 APIs to implement various pieces of
functionality. WASIp3 brings native async support over WASIp2, which integrates
well with Rust's `async` ecosystem. Additionally a future release of Rust's
`wasm32-wasip3` target will support cooperative threading and `std::thread`
APIs.

The original proposal for adding this target can be found in
[rust-lang/compiler-team#1001](https://github.com/rust-lang/compiler-team/issues/1001) and this target is first available on stable in
Rust 1.100.0. A notable major change from historical WebAssembly targets is that
the ABI of this target is slightly different. The linear memory shadow stack
pointer is stored in a component model task context slot instead of a
WebAssembly` global`. Additionally the base pointer of TLS is managed
differently than other targets. These changes are made to enable cooperative
multithreading on this target.

> **Note**: As of 2026-09-03 cooperative multithreading is not yet supported on
> this target in Rust. The component model specification and library support
> work for this is in-development and not yet complete, but it's expected to be
> complete before the end of the year. Before that time spawning a thread via
> `std::thread` will return an error. Note though that this support can be
> tested through the [instructions below](cooperative-multithreading.md).

## Target maintainers

[@alexcrichton](https://github.com/alexcrichton)
[@yoshuawuyts](https://github.com/yoshuawuyts)

## Requirements

This target is cross-compiled. The target supports `std` fully. This target
requires LLVM 23 to be used and additionally requires `wasi-sdk-34`-or-later if
you're building it locally or linking with this externally.

## Platform requirements

WebAssembly runtimes that want to execute components compiled for this target
must support WASI 0.3.0 and the requisite required component model features
(notably async). Two example runtimes for WASIp3 are [Wasmtime](https://wasmtime.dev/) and [Jco](https://github.com/bytecodealliance/jco).

Source: [`wasm32-wasip3`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/wasm32-wasip3.html).
