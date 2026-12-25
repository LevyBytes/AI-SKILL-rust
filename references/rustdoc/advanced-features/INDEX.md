# Advanced features

- Open when items behind `cfg(windows)` or a feature are missing from docs built elsewhere. [`#[cfg(doc)]`: documenting items for other platforms or features](cfg-doc.md).
- Open when listing several alternative names in one attribute, or asking which characters they may contain. [Adding search aliases with `#[doc(alias)]`](search-aliases.md).
- Open when building a search URL with `?search=%s` and `go_to_first=true`. [Searching rustdoc from the browser's address bar](custom-search-engines.md).
- Open when a type's layout attribute, such as `repr(transparent)`, is missing from its page or should stay private. [When `#[repr(...)]` is shown in the docs](documenting-repr.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
