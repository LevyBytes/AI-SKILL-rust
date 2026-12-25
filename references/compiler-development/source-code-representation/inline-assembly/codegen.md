# Inline assembly codegen: LLVM operands and constraint codes

Operands are lowered one more time before being passed to LLVM codegen.
This is represented by the [`InlineAsmOperandRef` type](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_codegen_ssa/traits/enum.InlineAsmOperandRef.html) from `rustc_codegen_ssa`.

The operands are lowered to LLVM operands and constraint codes as follows:

- `out` and the output part of `inout` operands are added first, as required by LLVM.
  Late output operands have a `=` prefix added to their constraint code,
  and non-late output operands have a `=&` prefix added to their constraint code.
- `in` operands are added normally.
- `inout` operands are tied to the matching output operand.
- `sym` operands are passed as function pointers or pointers,
  using the `"s"` constraint.
- `const` operands are formatted to a string and directly inserted in the template string.

The template string is converted to LLVM form:

- `$` characters are escaped as `$$`.
- `const` operands are converted to strings and inserted directly.
- Placeholders are formatted as `${X:M}`,
  where `X` is the operand index and `M` is the modifier character.
  Modifiers are converted from the Rust form to the LLVM form.

The various options are converted to clobber constraints or LLVM attributes;
refer to the [RFC](https://github.com/Amanieu/rfcs/blob/inline-asm/text/0000-inline-asm.md#mapping-to-llvm-ir) for more details.

Note that LLVM is sometimes rather picky about what types it accepts for certain constraint codes
so we sometimes need to insert conversions to/from a supported type.
See the target-specific ISelLowering.cpp files in LLVM
for details of what types are supported for each register class.

Source: [`asm`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/asm.md#codegen).
