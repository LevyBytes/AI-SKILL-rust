# Panic: behavior and panic strategy

## Panic

r[panic]

r[panic.intro]
Rust provides a mechanism to prevent a function from returning normally, and instead "panic," which is a response to an error condition that is typically not expected to be recoverable within the context in which the error is encountered.

r[panic.lang-ops]
Some language constructs, such as out-of-bounds [array indexing](../statements-and-expressions/expressions/array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions), panic automatically.

r[panic.control]
There are also language features that provide a level of control over panic behavior:

* A [_panic handler_](the-panic-handler-attribute.md#the-panic_handler-attribute) defines the behavior of a panic.
* [FFI ABIs](../items/functions/unwinding-across-abi-boundaries.md) may alter how panics behave.

> [!NOTE]
> The standard library provides the capability to explicitly panic via the [`panic!` macro](../../std/macros/panic-macro.md).

## Panic strategy

r[panic.strategy]

r[panic.strategy.intro]
The _panic strategy_ defines the kind of panic behavior that a crate is built to support.

> [!NOTE]
> The panic strategy can be chosen in `rustc` with the [`-C panic`](../../compiler/command-line-arguments/codegen-options/panic-unwind-tables-and-frame-pointers.md#panic) CLI flag.
>
> When generating a binary, dylib, cdylib, or staticlib and linking with `std`, the `-C panic` CLI flag also influences which [panic handler](the-panic-handler-attribute.md#the-panic_handler-attribute) is used.

> [!NOTE]
> When compiling code with the `abort` panic strategy, the optimizer may assume that unwinding across Rust frames is impossible, which can result in both code-size and runtime speed improvements.

> [!NOTE]
> See [link.unwinding](../mixed-rust-and-foreign-codebases.md) for restrictions on linking crates with different panic strategies. An implication is that crates built with the `unwind` strategy can use the `abort` panic handler, but the `abort` strategy cannot use the `unwind` panic handler.

Source: [`panic`](https://doc.rust-lang.org/1.100.1/reference/panic.html).
