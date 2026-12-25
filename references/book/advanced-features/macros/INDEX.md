# Macros

- Open when deciding whether a task needs a variable number of arguments or code generation. [Macros: The Difference Between Macros and Functions](macros-compared-with-functions.md).
- Open when reading or writing a first `macro_rules!` with `#[macro_export]`. [Declarative Macros for General Metaprogramming: a simplified `vec!` macro definition](a-simplified-vec-macro-definition.md).
- Open when decoding `$( $x:expr ),*` symbol by symbol. [How the `vec!` macro pattern matches its arguments](how-the-vec-macro-pattern-matches-its-arguments.md).
- Open when asking how a function from `TokenStream` to `TokenStream` is declared and why it needs its own crate. [Procedural Macros for Generating Code from Attributes](procedural-macros-for-generating-code.md).
- Open when planning what `#[derive(HelloMacro)]` should give a user. [Custom `derive` Macros: the `HelloMacro` trait and its intended use](the-hello-macro-trait-and-its-intended-use.md).
- Open when setting `proc-macro = true`, adding `syn` and `quote`, and marking a function with `proc_macro_derive`. [The procedural macro crate and its function](the-procedural-macro-crate-and-its-function.md).
- Open when asking what the parsed struct looks like or why the macro may panic. [Parsing the input into a `DeriveInput` with `syn`](parsing-the-input-into-a-derive-input.md).
- Open when inserting the type's name into generated code and testing the finished derive. [Generating the trait implementation with `quote!`](generating-the-trait-implementation-with-quote.md).
- Open when an attribute such as `#[route(GET, "/")]` should rewrite the item below it. [Attribute-Like Macros](attribute-like-macros.md).
- Open when a macro such as `sql!(...)` should parse its own input with Rust code. [Function-Like Macros](function-like-macros.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
