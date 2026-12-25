# Attribute `proc_macro`

Defines a function-like procedural macro.

Applied to a `pub` function at the root of a proc-macro crate, `proc_macro` makes that function usable as a macro invoked as
`foo!(...)` in other crates. The function receives the tokens written inside the invocation as a [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) and returns
the [`TokenStream`](../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) that replaces the invocation:

```rust,ignore
# extern crate proc_macro;
use proc_macro::TokenStream;

#[proc_macro]
pub fn foo(input: TokenStream) -> TokenStream {
   "fn answer() -> u32 { 67 }".parse().unwrap()
}
```

The macro can only be invoked from other crates, not from the crate where it is defined:

```rust,ignore
use my_macro_crate::foo;

// Expands to `fn answer() -> u32 { 67 }`.
foo!();

fn main() {
   println!("{}", answer()); // Prints 67
}
```

The attribute is only usable with crates of the `proc-macro` crate type, which is set in the crate's `Cargo.toml`
with `proc-macro = true` in the `[lib]` section. Using it anywhere else is a compilation error:

```text
error: the `#[proc_macro]` attribute is only usable with crates of the `proc-macro` crate type
--> src/lib.rs:4:1
 |
4| #[proc_macro]
 | ^^^^^^^^^^^^
```

For more information, see the Reference on [function-like procedural macros](../../language/macros/the-proc-macro-attribute.md) and the [`proc_macro`](../../compiler-crates/proc-macro/proc-macro-crate.md) crate documentation.

Source: [`attribute_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/attribute_docs.rs#L510).
