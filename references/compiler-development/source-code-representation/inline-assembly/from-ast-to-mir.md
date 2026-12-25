# Inline assembly from AST to MIR

## AST

`InlineAsm` is represented as an expression in the AST with the [`ast::InlineAsm` type](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/ast/struct.InlineAsm.html).

The `asm!` macro is implemented in `rustc_builtin_macros` and outputs an `InlineAsm` AST node.
The template string is parsed using `fmt_macros`,
positional and named operands are resolved to explicit operand indices.
Since target information is not available to macro invocations,
validation of the registers and register classes is deferred to AST lowering.

## HIR

`InlineAsm` is represented as an expression in the HIR with the [`hir::InlineAsm` type](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/struct.InlineAsm.html).

AST lowering is where `InlineAsmRegOrRegClass` is converted from `Symbol`s to an actual register or
register class.
If any modifiers are specified for a template string placeholder, these are
validated against the set allowed for that operand type.
Finally, explicit registers for inputs and
outputs are checked for conflicts (same register used for different operands).

## Type checking

Each register class has an allowlist of types that it may be used with.
After the types of all operands have been determined,
the `intrinsicck` pass will check that these types are in the allowlist.
It also checks that split `inout` operands have compatible types and that `const`
operands are integers or floats.
Suggestions are emitted where needed if a template modifier should
be used for an operand based on the type that was passed into it.

## THIR

`InlineAsm` is represented as an expression in the THIR with the [`InlineAsmExpr` type](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/thir/struct.InlineAsmExpr.html).

The only significant change compared to HIR is that `Sym` has been lowered to either a `SymFn`
whose `expr` is a `Literal` ZST of the `fn`,
or a `SymStatic` which points to the `DefId` of a `static`.

## MIR

`InlineAsm` is represented as a `Terminator` in the MIR with the [`TerminatorKind::InlineAsm` variant](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/enum.TerminatorKind.html#variant.InlineAsm)

As part of THIR lowering, `InOut` and `SplitInOut` operands are lowered to a split form with a
separate `in_value` and `out_place`.

Semantically, the `InlineAsm` terminator is similar to the `Call` terminator except that it has
multiple output places where a `Call` only has a single return place output.

Source: [`asm`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/asm.md#ast).
