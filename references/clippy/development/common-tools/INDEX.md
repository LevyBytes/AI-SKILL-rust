# Common operations in a lint

- Open when looking for background on compilation stages, diagnostic items or the `ty` module. [Common tools for writing lints: overview and compiler guide links](overview-and-compiler-guide-links.md).
- Open when using `expr_ty` and the lint context's `TypeckResults` inside `check_expr`. [Retrieving the type of an expression](retrieving-the-type-of-an-expression.md).
- Open when matching `ExprKind::MethodCall` and comparing the name with a symbol. [Checking whether an expression calls a specific method](checking-for-a-method-call.md).
- Open when testing for `Option`, a range or `Result` by diagnostic item, lang item or path. [Checking for a specific type](checking-for-a-specific-type.md).
- Open when calling `implements_trait` with a lang item or diagnostic item, with or without generic arguments. [Checking whether a type implements a trait](checking-for-a-trait-implementation.md).
- Open when examining an `impl` item's name, `self` parameter and return type in `check_impl_item`. [Checking whether a type defines a specific method](checking-for-a-method-definition.md).
- Open when a snippet should ignore expanded code, or a check compares two spans. [Macro helpers in lints: `from_expansion`, span contexts and `in_external_macro`](macros-and-expansions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
