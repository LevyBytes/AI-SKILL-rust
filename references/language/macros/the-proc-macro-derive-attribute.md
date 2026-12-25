# The `proc_macro_derive` attribute: derive macros

r[macro.proc.derive]

r[macro.proc.derive.intro]
Applying the *`proc_macro_derive` [attribute](../attributes/attributes.md)* to a function defines a *derive macro* that can be invoked by the [`derive` attribute](../attributes/the-derive-attribute.md). These macros are given the token stream of a [struct](../items/structs.md), [enum](../items/enumerations/enum-syntax-and-constructors.md), or [union](../items/unions/unions.md) definition and can emit new [items](../items/items.md) after it. They can also declare and use [derive macro helper attributes](derive-macro-helper-attributes.md).

> [!EXAMPLE]
> This derive macro ignores its input and appends tokens that define a function.
>
> 
> ```rust,ignore
> # #![crate_type = "proc-macro"]
> extern crate proc_macro;
> use proc_macro::TokenStream;
>
> #[proc_macro_derive(AnswerFn)]
> pub fn derive_answer_fn(_item: TokenStream) -> TokenStream {
>     "fn answer() -> u32 { 42 }".parse().unwrap()
> }
> ```
>
> To use it, we might write:
>
> 
> ```rust,ignore
> extern crate proc_macro_examples;
> use proc_macro_examples::AnswerFn;
>
> #[derive(AnswerFn)]
> struct Struct;
>
> fn main() {
>     assert_eq!(42, answer());
> }
> ```

r[macro.proc.derive.syntax]
The syntax for the `proc_macro_derive` attribute is:

```grammar,attributes
@root ProcMacroDeriveAttribute ->
    `proc_macro_derive` `(` DeriveMacroName ( `,` DeriveMacroAttributes )? `,`? `)`

DeriveMacroName -> IDENTIFIER

DeriveMacroAttributes ->
    `attributes` `(` ( IDENTIFIER (`,` IDENTIFIER)* `,`?)? `)`
```

The name of the derive macro is given by DeriveMacroName. The optional `attributes` argument is described in [macro.proc.derive.attributes](derive-macro-helper-attributes.md).

r[macro.proc.derive.allowed-positions]
The `proc_macro_derive` attribute may only be applied to a `pub` function with the [Rust ABI](../items/functions/extern-function-qualifier.md) defined in the root of the crate with a type of `fn(TokenStream) -> TokenStream`  where [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) comes from the [`proc_macro` crate](../conditional-compilation/test-debug-assertions-proc-macro-and-panic.md). The function may be `const` and may use `extern` to explicitly specify the Rust ABI, but it may not use any other [qualifiers](../items/functions/functions.md) (e.g. it may not be `async` or `unsafe`).

r[macro.proc.derive.duplicates]
The `proc_macro_derive` attribute may be used only once on a function.

r[macro.proc.derive.namespace]
The `proc_macro_derive` attribute publicly defines the derive macro in the [macro namespace](../names/namespaces.md) in the root of the crate.

r[macro.proc.derive.output]
The input [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) is the token stream of the item to which the `derive` attribute is applied. The output [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) must be a (possibly empty) set of items. These items are appended following the input item within the same [module](../items/modules.md) or [block](../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md).

Source: [`procedural-macros`](https://doc.rust-lang.org/1.100.1/reference/procedural-macros.html#the-proc_macro_derive-attribute).
