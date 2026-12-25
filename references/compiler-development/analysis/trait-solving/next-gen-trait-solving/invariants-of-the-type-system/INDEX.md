# Invariants of the type system

- Open when asking which guarantees hold today and whether the solver may return a wrong success or a spurious error. [Type system invariants: soundness, completeness and ambiguity](soundness-and-completeness.md).
- Open when an alias or const item could have two results or an ill-formed one. [Type system invariants: normalization and const evaluation](normalization-and-const-evaluation.md).
- Open when equal types get different ids, or different `'static` types share one. [Type system invariants: structural and semantic equality and `TypeId`](type-equality-and-type-id.md).
- Open when an ICE or unsoundness appears because a goal proven earlier fails in borrowck, codegen or with other lifetimes. [Type system invariants: goals keep their result after HIR typeck](goals-across-compiler-phases.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
