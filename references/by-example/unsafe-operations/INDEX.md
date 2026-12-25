# Unsafe Operations and inline assembly

- Open when dereferencing `*const u32` or calling `slice::from_raw_parts`. [Unsafe Operations: Raw Pointers and calling unsafe functions](unsafe-operations.md).
- Open when a single `nop` should be inserted, or asking which architectures are supported. [Inline assembly: Basic usage of `asm!`](inline-assembly-basic-usage.md).
- Open when moving a value into and out of a register with `in`, `out`, `inout` and `{}` placeholders. [Inputs and outputs](inputs-and-outputs.md).
- Open when the register allocator should reuse an input register for the result. [Late output operands: `lateout` and `inlateout`](late-output-operands.md).
- Open when an instruction like `out` or `mul` demands fixed registers. [Explicit register operands such as `"eax"`](explicit-register-operands.md).
- Open when `cpuid` or a helper register overwrites values the compiler relies on. [Clobbered registers with `out(...) _`](clobbered-registers.md).
- Open when assembly calls an `extern "C"` function. [Symbol operands and ABI clobbers: `sym` and `clobber_abi`](symbol-operands-and-abi-clobbers.md).
- Open when an instruction needs the high byte or another part of a register. [Register template modifiers such as `{0:h}`](register-template-modifiers.md).
- Open when an instruction such as `fldcw` takes its operand from memory. [Memory address operands](memory-address-operands.md).
- Open when a loop inside `asm!` needs local numeric labels such as `2:` and `2b`. [Labels in inline assembly](labels.md).
- Open when telling the compiler that a block has no side effects, so that it optimizes better. [Inline assembly: Options such as `pure`, `nomem` and `nostack`](inline-assembly-options.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
