# Scopes of names

- Open when a function or type is used before its declaration, or inside a nested block. [Scopes: item scopes](item-scopes.md).
- Open when a variable from `let`, `match`, `if let` or a parameter is not visible where it is used. [Pattern binding scopes](pattern-binding-scopes.md).
- Open when an inner item cannot use the type parameter of its outer function, or declares one with the same name. [Generic parameter scopes and generic parameter shadowing](generic-parameter-scopes-and-shadowing.md).
- Open when a lifetime is undeclared at its use, or comes from a higher-ranked binder. [Lifetime scopes, including `for<'a>` and `impl Trait`](lifetime-scopes.md).
- Open when a `break 'a` inside a closure, `async` block or nested loop cannot see its label. [Loop label scopes](loop-label-scopes.md).
- Open when a local name should replace a prelude name, or a helper attribute is visible only on its item. [Prelude scopes, `macro_rules` scopes and derive macro helper attributes](prelude-macro-and-derive-helper-scopes.md).
- Open when `Self` is used in the generics, where clause or body of a definition and may not be in scope. [`Self` scope](self-scope.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
