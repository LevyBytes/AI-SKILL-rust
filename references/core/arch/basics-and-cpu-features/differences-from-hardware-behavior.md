# `core::arch`: where intrinsics differ from their hardware instructions

## Differences from pure hardware behavior

While the intrinsics in this module exist to expose particular instructions of the underlying
hardware, not all of them behave *exactly* like their corresponding instructions.

* Floating-point operations are subject to the usual [Rust semantics for NaN
  values](../../primitive-types/float-types/nan-bit-patterns.md#nan-bit-patterns).
* Operations that read or write the floating-point status register generally cannot be meaningfully
  used because Rust makes no guarantee about when and where floating-point operations can be
  executed. In particular, it is generally undefined behavior to change the default rounding or
  exception behavior.
* Some operations have special memory-model effects that are incompatible with the Rust Abstract
  Machine, which means they are subject to more strict requirements than they would be in an
  assembly program. Most notably, this applies to [non-temporal ("streaming") stores on
  x86](../x86/sse/mm-sfence.md).

Source: [`arch.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/arch.rs).
