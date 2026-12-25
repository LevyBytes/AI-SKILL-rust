# Checking types in a lint

- Open when calling `expr_ty` or `pat_ty`, or looking for compiler guide pages on types and diagnostic items. [Getting an expression's type: `LateContext` and `TypeckResults`](getting-the-type-of-an-expression.md).
- Open when using `is_char` and similar methods, or matching on `kind()` to recognize a struct or enum. [`Ty` and `TyKind`: asking what a type is](ty-and-ty-kind.md).
- Open when turning a type from the source into the checked one with `lower_ty` or `node_type`, or asking why two equal types differ in HIR. [`hir::Ty` and `ty::Ty`: the written type and the compiler's type](hir-ty-and-ty-ty.md).
- Open when a type such as `[u8]` has to be constructed with `Ty::new_slice` for a later check. [Creating a `Ty` in a lint](creating-types-programmatically.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
