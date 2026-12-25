# The `proc_macro` attribute: function-like macros

r[macro.proc.proc_macro]

r[macro.proc.proc_macro.intro]
The *`proc_macro` [attribute](../attributes/attributes.md)* defines a [function-like](where-macros-can-be-invoked.md) procedural macro.

> [!EXAMPLE]
> This macro definition ignores its input and emits a function `answer` into its scope.
>
> 
> ```rust,ignore
> # #![crate_type = "proc-macro"]
> extern crate proc_macro;
> use proc_macro::TokenStream;
>
> #[proc_macro]
> pub fn make_answer(_item: TokenStream) -> TokenStream {
>     "fn answer() -> u32 { 42 }".parse().unwrap()
> }
> ```
>
> We can use it in a binary crate to print "42" to standard output.
>
> 
> ```rust,ignore
> extern crate proc_macro_examples;
> use proc_macro_examples::make_answer;
>
> make_answer!();
>
> fn main() {
>     println!("{}", answer());
> }
> ```

r[macro.proc.proc_macro.syntax]
The `proc_macro` attribute uses the [MetaWord](../attributes/meta-item-attribute-syntax.md) syntax.

r[macro.proc.proc_macro.allowed-positions]
The `proc_macro` attribute may only be applied to a `pub` function of type `fn(TokenStream) -> TokenStream` where [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) comes from the [`proc_macro` crate](../conditional-compilation/test-debug-assertions-proc-macro-and-panic.md). It must have the ["Rust" ABI](../items/functions/extern-function-qualifier.md). No other function qualifiers are allowed. It must be located in the root of the crate.

r[macro.proc.proc_macro.duplicates]
The `proc_macro` attribute may only be specified once on a function.

r[macro.proc.proc_macro.namespace]
The `proc_macro` attribute publicly defines the macro in the [macro namespace](../names/namespaces.md) in the root of the crate with the same name as the function.

r[macro.proc.proc_macro.behavior]
A function-like macro invocation of a function-like procedural macro will pass what is inside the delimiters of the macro invocation as the input [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) argument and replace the entire macro invocation with the output [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) of the function.

r[macro.proc.proc_macro.invocation]
Function-like procedural macros may be invoked in any macro invocation position, which includes:

- [Statements](../statements-and-expressions/statements/statements.md)
- [Expressions](../statements-and-expressions/expressions/expressions.md)
- [Patterns](../patterns/patterns.md)
- [Type expressions](../type-system/types/type-expressions.md)
- [Item](../items/items.md) positions, including items in [`extern` blocks](../items/external-blocks/external-blocks.md)
- Inherent and trait [implementations](../items/implementations/implementations.md)
- [Trait definitions](../items/traits/traits.md)

Source: [`procedural-macros`](https://doc.rust-lang.org/1.100.1/reference/procedural-macros.html#the-proc_macro-attribute).
