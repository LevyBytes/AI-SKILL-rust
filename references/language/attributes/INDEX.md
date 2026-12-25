# Attributes

- Open when writing `#[...]` or `#![...]` and the general rules for placement or for the unsafe form are in question. [Attributes: inner and outer syntax, `unsafe(...)` and the kinds of attributes](attributes.md).
- Open when a reference page names a form such as `MetaListPaths` and the accepted spelling of the arguments is needed. [Meta item attribute syntax: `MetaWord`, `MetaNameValueStr` and the list forms](meta-item-attribute-syntax.md).
- Open when it matters whether an attribute removes itself during expansion, or how a tool gets attributes of its own. [Active and inert attributes, and tool attributes such as `rustfmt::skip`](active-inert-and-tool-attributes.md).
- Open when looking for the attribute that does something, or for the chapter of a known one, grouped by purpose. [Built-in attributes index](built-in-attributes-index.md).
- Open when `#[derive(...)]` is written on a type and its placement, order or generated implementations are in question. [The `derive` attribute](the-derive-attribute.md).
- Open when a derive macro emits an `impl` block that lints should treat as generated code. [The `automatically_derived` attribute](the-automatically-derived-attribute.md).
- Open when a function is marked with `#[test]`, `#[ignore]` or `#[should_panic]`, and its allowed signature or its result is in question. [Testing attributes](testing/INDEX.md).
- Open when changing which warnings and errors the compiler reports: lint levels such as `allow`, `expect` and `deny`, `deprecated`, `must_use`, or custom messages with `diagnostic::on_unimplemented`. [Diagnostic attributes](diagnostics/INDEX.md).
- Open when an attribute should influence the compiled code of a function: `inline`, `cold`, `naked`, `no_builtins`, `target_feature`, `track_caller` or `instruction_set`. [Code generation attributes](code-generation/INDEX.md).
- Open when a public struct, enum or variant may gain fields or variants later without breaking other crates. [Type system attributes: `non_exhaustive`, where it applies and its effect on constructors](declaring-non-exhaustive-types.md).
- Open when a `match`, a struct pattern or an `as` cast on a foreign `#[non_exhaustive]` type fails to compile. [Matching non-exhaustive types from another crate](matching-non-exhaustive-types-from-another-crate.md).
- Open when macro expansion or auto-dereferencing stops because it goes too deep. [Limits: the `recursion_limit` attribute](the-recursion-limit-attribute.md).
- Open when a maximum is set for the type substitutions made while a concrete type is built during monomorphization. [The `type_length_limit` attribute](the-type-length-limit-attribute.md).
- Open when types or macros should look better in a debugger: `debugger_visualizer` with Natvis or GDB files, and `collapse_debuginfo`. [Debugger attributes](debugger/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
