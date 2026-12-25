# Checking traits in a lint

- Open when asking which of three ways fits a trait, or testing for `Iterator` with `get_diagnostic_item` and `implements_trait`. [Checking a trait through its diagnostic item](using-diagnostic-items.md).
- Open when testing for `Drop`, `Copy` or another trait the compiler itself knows. [Checking a trait through its lang item](using-lang-items.md).
- Open when a trait such as `core::iter::Step` has no diagnostic or lang item. [Checking a trait through its path in `clippy_utils::paths`](using-type-path.md).
- Open when testing whether a type implements `Borrow<[u8]>` or another trait for one specific parameter. [Checking a generic trait: building its type arguments](traits-with-type-parameters.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
