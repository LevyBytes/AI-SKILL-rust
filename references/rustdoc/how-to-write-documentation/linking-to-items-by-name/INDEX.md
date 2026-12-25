# Intra-doc links

- Open when writing `[Bar]`, `[text](Bar)` or a reference link in a doc comment. [Linking to items by name: the accepted link forms](link-forms.md).
- Open when linking to `Self`, an associated item, a generic type, a primitive or a section of another page. [What an intra-doc link can point to](valid-links.md).
- Open when rustdoc warns that a path matches a type and a function or macro of the same name. [Ambiguous links: `struct@Foo`, `fn@Foo`, `Foo()` and `foo!()`](namespaces-and-disambiguators.md).
- Open when a link works in one crate and fails, or gives no warning, where the item is re-exported. [How links resolve across re-exports, crates and macros](re-exports-and-scoping.md).
- Open when a target is missing because of `cfg` and brackets appear in the page. [How an unresolved link is rendered](links-that-cannot-be-generated.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
