# Inline assembly: template pieces, operands and options

## Overview

Inline assembly in rustc mostly revolves around taking an `asm!` macro invocation and plumbing it
through all of the compiler layers down to LLVM codegen.
Throughout the various stages,
an `InlineAsm` generally consists of 3 components:

- The template string, which is stored as an array of `InlineAsmTemplatePiece`.
  Each piece represents either a literal or a placeholder for an operand
  (just like format strings).

  ```rust
  pub enum InlineAsmTemplatePiece {
      String(String),
      Placeholder { operand_idx: usize, modifier: Option<char>, span: Span },
  }
  ```

- The list of operands to the `asm!` (`in`, `[late]out`, `in[late]out`, `sym`, `const`).
  These are represented differently at each stage of lowering,
  but follow a common pattern:
  - `in`, `out`, and `inout` all have an associated register class (`reg`)
    or explicit register (`"eax"`).
  - `inout` has 2 forms:
    one with a single expression that is both read from and written to,
    and one with two separate expressions for the input and output parts.
  - `out` and `inout` have a `late` flag (`lateout` / `inlateout`) to indicate that the register
    allocator is allowed to reuse an input register for this output.
  - `out` and the split variant of `inout` allow `_` to be specified for an output,
    which means that the output is discarded.
    This is used to allocate scratch registers for assembly code.
  - `const` refers to an anonymous constants,
    and generally works like an inline const.
  - `sym` is a bit special since it only accepts a path expression,
    which must point to a `static` or a `fn`.

- The options set at the end of the `asm!` macro.
  The only ones that are of particular interest to
  rustc are `NORETURN` which makes `asm!` return `!` instead of `()`,
  and `RAW` which disables format string parsing.
  The remaining options are mostly passed through to LLVM with little processing.

  ```rust
  bitflags::bitflags! {
      pub struct InlineAsmOptions: u16 {
          const PURE = 1 << 0;
          const NOMEM = 1 << 1;
          const READONLY = 1 << 2;
          const PRESERVES_FLAGS = 1 << 3;
          const NORETURN = 1 << 4;
          const NOSTACK = 1 << 5;
          const ATT_SYNTAX = 1 << 6;
          const RAW = 1 << 7;
          const MAY_UNWIND = 1 << 8;
      }
  }
  ```

Source: [`asm`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/asm.md).
