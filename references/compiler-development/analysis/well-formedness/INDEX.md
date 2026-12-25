# Well-formedness

- Open when telling term checks from item-wfck, or a parameter count, lifetime or syntax error belongs to another phase. [What well-formedness (WF) is and is not in rustc](what-well-formedness-covers.md).
- Open when listing what must hold for a type such as `Vec<str>` or a const argument such as `6`. [Well-formedness of type-level terms: obligations](type-level-terms.md).
- Open when a signature, impl or trait definition is checked where it is declared, separately from its body. [Well-formedness of items: item-wfck](items.md).
- Open when `dyn Trait` with an unsatisfiable where clause compiles, or a term escapes checking by being normalized first. [Skipped well-formedness checks: early normalization and trait objects](skipped-checks-in-trait-objects.md).
- Open when `for<'a> fn(Vec<[&'a ()]>)` or `type X = Vec<str>` is accepted although it is ill-formed. [Skipped well-formedness checks: binders and free type aliases](skipped-checks-in-binders-and-aliases.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
