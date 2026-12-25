# Procedural macros: expansion of proc macros and custom derive

Procedural macros are also expanded during parsing.
However, rather than having a parser in the compiler, proc macros are implemented as custom,
third-party crates.
The compiler will compile the proc macro crate and
specially annotated functions in them (i.e. the proc macro itself), passing
them a stream of tokens.
A proc macro can then transform the token stream and
output a new token stream, which is synthesized into the AST.

The token stream type used by proc macros is _stable_, so `rustc` does not use it internally.
The compiler's (unstable) token stream is defined in
[`rustc_ast::tokenstream::TokenStream`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/tokenstream/struct.TokenStream.html).
This is converted into the stable [`proc_macro::TokenStream`](../../../../compiler-crates/proc-macro/token-stream-struct/token-stream-struct.md) and back in
[`rustc_expand::proc_macro`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/proc_macro/index.html) and [`rustc_expand::proc_macro_server`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/proc_macro_server/index.html).
Since the Rust ABI is currently unstable, we use the C ABI for this conversion.

## Custom Derive

Custom derives are a special type of proc macro.

## Macros By Example and Macros 2.0

There is an legacy and mostly undocumented effort to improve the MBE system
by giving it more hygiene-related features, better scoping and visibility
rules, etc. Internally this uses the same machinery as today's MBEs with some
additional syntactic sugar and are allowed to be in namespaces.

Source: [`macro-expansion`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/macro-expansion.md#procedural-macros).
