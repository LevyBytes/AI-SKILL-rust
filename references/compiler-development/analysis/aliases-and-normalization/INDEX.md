# Aliases and normalization

- Open when deciding whether a `TyKind::Alias` can still be normalized or must be treated as its own type. [Aliases: kinds, and rigid, ambiguous and unnormalized aliases](alias-kinds-and-rigid-aliases.md).
- Open when an alias is defined in terms of itself and never reaches an underlying type. [Diverging aliases](diverging-aliases.md).
- Open when a const item used in the type system appears as `ConstKind::Unevaluated` instead of an alias. [Const aliases](const-aliases.md).
- Open when choosing between replacing only the outermost alias and replacing every alias in a type. [What is normalization: structural vs deep, and the core logic](structural-and-deep-normalization.md).
- Open when compiler code must call a normalization function and the right one for this stage or solver is unclear. [How to normalize: entry points inside and outside the trait solver](how-to-normalize.md).
- Open when an unnormalized alias causes a bug, or a parameter environment or higher ranked type cannot be normalized. [When and where to normalize: old vs new solver](when-to-normalize-old-vs-new-solver.md).
- Open when working out whether the old or the new solver reports an error when a cyclic alias is normalized. [Handling uses of diverging aliases](handling-uses-of-diverging-aliases.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
