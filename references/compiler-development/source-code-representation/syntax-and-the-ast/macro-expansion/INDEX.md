# Macro expansion

- Open when looking up `ExtCtxt`, `Annotatable`, `MacResult` or the `rustc_expand` modules. [Macro expansion: where the code lives and its data structures](code-and-data-structures.md).
- Open when following the queue in `fully_expand_fragment`, or an unresolved macro still has to compile further. [Expansion and AST integration, with name resolution and error recovery](expansion-and-ast-integration.md).
- Open when a built-in macro needs a literal and its argument is itself a macro call. [Eager expansion of macro arguments](eager-expansion.md).
- Open when identifiers from a macro body and its caller share a name and must not collide. [Hygiene and hierarchies: `ExpnId` and `HygieneData`](hygiene-and-hierarchies.md).
- Open when `ExpnData::parent` and `ExpnData::call_site` give different answers for a nested invocation. [The expansion order and call-site hierarchies, and backtraces](expansion-order-and-call-site.md).
- Open when a macro defines another macro and marks must be applied to `SyntaxContext` in order. [The macro definition hierarchy: `SyntaxContextData`](the-macro-definition-hierarchy.md).
- Open when seeing how `macro_rules!` patterns bind `$mvar` tokens and substitute them. [Producing macro output: macros by example (MBE)](macros-by-example.md).
- Open when a `macro_rules!` matcher is ambiguous or fails, and the NFA-like matching must be traced. [The MBE parser: `parse_tt` and its result](the-mbe-parser.md).
- Open when token streams are passed to a third-party crate during expansion. [Procedural macros: expansion of proc macros and custom derive](procedural-macros.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
