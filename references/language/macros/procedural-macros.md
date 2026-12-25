# Procedural macros: crate type, the `proc_macro` crate and hygiene

## Procedural macros

r[macro.proc]

r[macro.proc.intro]
*Procedural macros* allow creating syntax extensions as execution of a function. Procedural macros come in one of three flavors:

* [Function-like macros](the-proc-macro-attribute.md) - `custom!(...)`
* [Derive macros](the-proc-macro-derive-attribute.md) - `#[derive(CustomDerive)]`
* [Attribute macros](an-attribute-macro-and-what-it-does.md) - `#[CustomAttribute]`

Procedural macros allow you to run code at compile time that operates over Rust syntax, both consuming and producing Rust syntax. You can sort of think of procedural macros as functions from an AST to another AST.

r[macro.proc.def]
Procedural macros must be defined in the root of a crate with the [crate type](../crate-types-and-linkage.md) of `proc-macro`. The macros may not be used from the crate where they are defined, and can only be used when imported in another crate.

> [!NOTE]
> When using Cargo, Procedural macro crates are defined with the `proc-macro` key in your manifest:
>
> ```toml
> [lib]
> proc-macro = true
> ```

r[macro.proc.result]
As functions, they must either return syntax, panic, or loop endlessly. Returned syntax either replaces or adds the syntax depending on the kind of procedural macro. Panics are caught by the compiler and are turned into a compiler error. Endless loops are not caught by the compiler which hangs the compiler.

Procedural macros run during compilation, and thus have the same resources that the compiler has. For example, standard input, error, and output are the same that the compiler has access to. Similarly, file access is the same. Because of this, procedural macros have the same security concerns that [Cargo's build scripts](../../cargo/cargo-reference/build-scripts/overview-and-life-cycle.md) have.

r[macro.proc.error]
Procedural macros have two ways of reporting errors. The first is to panic. The second is to emit a [`compile_error`](../../core/macros/compile-error-macro.md) macro invocation.

## The `proc_macro` crate

r[macro.proc.proc_macro-crate]

r[macro.proc.proc_macro-crate.intro]
Procedural macro crates almost always will link to the compiler-provided [`proc_macro` crate](../conditional-compilation/test-debug-assertions-proc-macro-and-panic.md). The `proc_macro` crate provides types required for writing procedural macros and facilities to make it easier.

r[macro.proc.proc_macro-crate.token-stream]
This crate primarily contains a [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) type. Procedural macros operate over *token streams* instead of AST nodes, which is a far more stable interface over time for both the compiler and for procedural macros to target. A *token stream* is roughly equivalent to `Vec<TokenTree>` where a `TokenTree` can roughly be thought of as lexical token. For example `foo` is an `Ident` token, `.` is a `Punct` token, and `1.2` is a `Literal` token. The `TokenStream` type, unlike `Vec<TokenTree>`, is cheap to clone.

r[macro.proc.proc_macro-crate.span]
All tokens have an associated `Span`. A `Span` is an opaque value that cannot be modified but can be manufactured. `Span`s represent an extent of source code within a program and are primarily used for error reporting. While you cannot modify a `Span` itself, you can always change the `Span` *associated* with any token, such as through getting a `Span` from another token.

## Procedural macro hygiene

r[macro.proc.hygiene]

Procedural macros are *unhygienic*. This means they behave as if the output token stream was simply written inline to the code it's next to. This means that it's affected by external items and also affects external imports.

Macro authors need to be careful to ensure their macros work in as many contexts as possible given this limitation. This often includes using absolute paths to items in libraries (for example, `::std::option::Option` instead of `Option`) or by ensuring that generated functions have names that are unlikely to clash with other functions (like `__internal_foo` instead of `foo`).

Source: [`procedural-macros`](https://doc.rust-lang.org/1.100.1/reference/procedural-macros.html).
