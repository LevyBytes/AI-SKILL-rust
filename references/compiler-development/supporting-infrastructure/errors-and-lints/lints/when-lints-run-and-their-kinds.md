# Lints: when they run and lint definition terms

## Lints

The compiler linting infrastructure is defined in the [`rustc_middle::lint`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/lint/index.html) module.

## When do lints run?

Different lints will run at different times based on what information the lint needs to do its job.
Some lints get grouped into *passes* where the lints
within a pass are processed together via a single visitor.
Some of the passes are:

- Pre-expansion pass: Works on [AST nodes](../../../source-code-representation/syntax-and-the-ast/lexing-and-parsing.md) before [macro expansion](../../../source-code-representation/syntax-and-the-ast/macro-expansion/code-and-data-structures.md).
  This should generally be avoided.
  - Example: [`keyword_idents`](../../../../compiler/lint-list/renamed-lints.md#keyword-idents) checks for identifiers that will become
    keywords in future editions, but is sensitive to identifiers used in macros.

- Early lint pass: Works on [AST nodes](../../../source-code-representation/syntax-and-the-ast/lexing-and-parsing.md) after [macro expansion](../../../source-code-representation/syntax-and-the-ast/macro-expansion/code-and-data-structures.md) and name
  resolution, just before [AST lowering](../../../source-code-representation/the-hir-high-level-ir/ast-lowering.md).
  These lints are for purely syntactical lints.
  - Example: The [`unused_parens`](../../../../compiler/lint-list/unused-code/unused-parens-lint.md) lint checks for parenthesized-expressions
    in situations where they are not needed, like an `if` condition.

- Late lint pass: Works on [HIR nodes](../../../source-code-representation/the-hir-high-level-ir/the-hir-and-the-crate-type.md), towards the end of [analysis](../../../analysis/analysis.md) (after
  borrow checking, etc.). These lints have full type information available.
  Most lints are late.
  - Example: The [`invalid_value`](../../../../compiler/lint-list/unsafe-and-numbers/invalid-value-lint.md) lint (which checks for obviously invalid
    uninitialized values) is a late lint because it needs type information to
    figure out whether a type allows being left uninitialized.

- MIR pass: Works on [MIR nodes](../../../source-code-representation/the-mir-mid-level-ir/introduction-and-data-types.md).
  This isn't quite the same as other passes;
  lints that work on MIR nodes have their own methods for running.
  - Example: The [`arithmetic_overflow`](../../../../compiler/lint-list/unsafe-and-numbers/arithmetic-overflow-lint.md) lint is emitted when it detects a
    constant value that may overflow.

Most lints work well via the pass systems, and they have a fairly
straightforward interface and easy way to integrate (mostly just implementing
a specific `check` function).
However, some lints are easier to write when
they live on a specific code path anywhere in the compiler.
For example, the [`unused_mut`](../../../../compiler/lint-list/unused-code/unused-mut-lint.md) lint is implemented in the borrow checker as it requires some
information and state in the borrow checker.

Some of these inline lints fire before the linting system is ready.
Those lints will be *buffered* where they are held until later phases of the
compiler when the linting system is ready.
See [Linting early in the compiler](linting-early-in-the-compiler.md).

## Lint definition terms

Lints are managed via the [`LintStore`](lint-store-and-lint-passes.md) and get registered in various ways.
The following terms refer to the different classes of lints
generally based on how they are registered.

- *Built-in* lints are defined inside the compiler source.
- *Driver-registered* lints are registered when the compiler driver is created
  by an external driver.
  This is the mechanism used by Clippy, for example.
- *Tool* lints are lints with a path prefix like `clippy::` or `rustdoc::`.
- *Internal* lints are the `rustc::` scoped tool lints that only run on the
  rustc source tree itself and are defined in the compiler source like a regular built-in lint.

More information about lint registration can be found in the [LintStore](lint-store-and-lint-passes.md) chapter.

Source: [`diagnostics`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics.md#lints).
