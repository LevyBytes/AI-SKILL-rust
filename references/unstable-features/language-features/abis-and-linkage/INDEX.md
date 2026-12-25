# Unstable language features: ABIs, inline assembly, foreign functions and linkage

- Open when `extern fn` without a named ABI should be an error, or when code must write `extern "C"` for a future edition. [`explicit_extern_abis` language feature](explicit-extern-abis-feature.md).
- Open when secure TrustZone-M firmware calls a function pointer in non-secure memory on Armv8-M. [`abi_cmse_nonsecure_call` language feature](abi-cmse-nonsecure-call-feature.md).
- Open when secure TrustZone-M firmware must offer a function that non-secure Armv8-M code may call. [`cmse_nonsecure_entry` language feature](cmse-nonsecure-entry-feature.md).
- Open when nightly code uses the `abi_msp430_interrupt` feature: in the MSP430 architecture, interrupt handlers have a special calling convention. [`abi_msp430_interrupt` language feature](abi-msp430-interrupt-feature.md).
- Open when PTX code must expose functions that the host can call through the CUDA API, with the `"ptx-kernel"` ABI. [`abi_ptx` language feature](abi-ptx-feature.md).
- Open when nightly code uses the `abi_vectorcall` feature: adds support for the Windows `"vectorcall"` ABI, the equivalent of `__vectorcall` in MSVC. [`abi_vectorcall` language feature](abi-vectorcall-feature.md).
- Open when nightly code uses the `ffi_const` feature: the `#[ffi_const]` attribute applies clang's `const` attribute to foreign functions declarations. [`ffi_const` language feature](ffi-const-feature.md).
- Open when nightly code uses the `ffi_pure` feature: the `#[ffi_pure]` attribute applies clang's `pure` attribute to foreign functions declarations. [`ffi_pure` language feature](ffi-pure-feature.md).
- Open when a native library should be linked only if one of its symbols is used, with `+as-needed` on a dynamic library or framework. [`native_link_modifiers_as_needed` language feature](native-link-modifiers-as-needed-feature.md).
- Open when `asm!` is rejected on an architecture such as MIPS, AVR or wasm32, or when a block must restore the flags register there. [`asm_experimental_arch` language feature: supported architectures and `preserves_flags`](asm-experimental-arch-feature.md).
- Open when choosing an operand such as `in(reg)` on an experimental architecture: which registers it covers, which value types fit and how the template prints them. [`asm_experimental_arch` language feature: Register classes, their types and template modifiers](asm-experimental-arch-register-classes.md).
- Open when naming one explicit register on an experimental architecture: its other names, and the registers that cannot be operands. [`asm_experimental_arch` language feature: Register aliases and unsupported registers](asm-experimental-arch-named-registers.md).
- Open when nightly code uses the `asm_experimental_reg` feature: this tracks support for additional registers in architectures where inline assembly is already stable. [`asm_experimental_reg` language feature](asm-experimental-reg-feature.md).
- Open when nightly code uses the `asm_goto_with_outputs` feature: this feature allows label operands to be used together with output operands. [`asm_goto_with_outputs` language feature](asm-goto-with-outputs-feature.md).
- Open when nightly code uses the `asm_unwind` feature: this feature adds a `may_unwind` option to `asm!` which allows an `asm` block to unwind stack. [`asm_unwind` language feature](asm-unwind-feature.md).
- Open when nightly code uses the `link_arg_attribute` feature: the `link_arg_attribute` feature allows passing arguments into the linker from inside of the source code. [`link_arg_attribute` language feature](link-arg-attribute-feature.md).
- Open when nightly code or a feature-gate error involves ABIs, linkage and functions, for example `abi_avr_interrupt`, `link_llvm_intrinsics` and `used_with_arg`. [Unstable language features: ABIs, linkage and functions](abis-and-linkage-features.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
