# `asm_experimental_arch` language feature: supported architectures and `preserves_flags`

The tracking issue for this feature is: [#93335](https://github.com/rust-lang/rust/issues/93335)

This feature tracks `asm!` and `global_asm!` support for the following architectures:

- NVPTX
- Hexagon
- MIPS32r2 and MIPS64r2
- wasm32
- BPF
- SPIR-V
- AVR
- MSP430
- M68k
- CSKY
- SPARC
- Xtensa

## Flags covered by `preserves_flags`

These flags registers must be restored upon exiting the asm block if the `preserves_flags` option is set:

- AVR
  - The status register `SREG`.
- MSP430
  - The status register `r2`.
- M68k
  - The condition code register `ccr`.
- SPARC
  - Integer condition codes (`icc` and `xcc`)
  - Floating-point condition codes (`fcc[0-3]`)
- CSKY
  - Condition/carry bit (C) in `PSR`.

Source: [`asm-experimental-arch`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/asm-experimental-arch.html).
