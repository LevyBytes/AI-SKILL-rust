# Syntax and the AST

- Open when asking in which order lexing, expansion, resolution and validation run. [Syntax and the AST: the steps before HIR](syntax-and-the-ast.md).
- Open when source text becomes tokens and then AST nodes, or a parser entry point is wanted. [Lexing and parsing: `rustc_lexer` and `rustc_parse`](lexing-and-parsing.md).
- Open when macros are expanded into the AST, hygiene is tracked or a macro parser is changed. [Macro expansion](macro-expansion/INDEX.md).
- Open when the compiler works out what a path or identifier refers to. [Name resolution](name-resolution/INDEX.md).
- Open when deciding whether an attribute is resolved by path, expanded as a macro or kept for later passes. [Attributes: builtin/inert and active](attributes.md).
- Open when tests in private modules must be reachable through `__test_reexports`. [The `#[test]` attribute: generated re-exports](test-attribute-and-re-exports.md).
- Open when the generated `main`, `TestDescAndFn` objects or the expanded source must be inspected. [`#[test]`: harness and test object generation](test-harness-generation.md).
- Open when tracing `panic_impl`, `rust_begin_unwind` and `panic_with_hook` before the runtime takes over. [Panicking step 1: invocation of the `panic!` macro in `core` and `std`](panic-macro-in-core-and-std.md).
- Open when `__rust_start_panic` hands a payload to the unwinder or aborts the process. [Panicking step 2: `panic_abort` and `panic_unwind`](the-panic-runtime.md).
- Open when adding a simple syntactic check on items that needs no types or resolution. [AST validation: `ast_passes` checks after expansion](ast-validation.md).
- Open when locating the unstable, accepted and removed tables and the active `Features` set. [Feature gate checking: definitions and collecting `#![feature]`](feature-gate-definitions.md).
- Open when syntax, an attribute or a `cfg` option must be rejected without its nightly feature. [Feature gate checking: parser gating, the checking pass and diagnostics](feature-gate-checking-pass.md).
- Open when the compiler calls library code for an operator, panic or allocation, or a `no_core` crate must provide one. [Lang items: `#[lang = "..."]`](lang-items.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
