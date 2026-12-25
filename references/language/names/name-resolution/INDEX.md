# Name resolution

- Open when asking at which point of compilation imports, ordinary names and associated items are looked up. [Name resolution: general rules, primary and type-relative stages](stages-of-name-resolution.md).
- Open when a macro expansion introduces a name that changes the meaning of its own path. [Expansion-time name resolution: stability and time travel errors](expansion-time-name-resolution.md).
- Open when an inner scope has an item with the same name as a `use` declaration outside it. [Expansion-time name resolution: imports and shadowing](imports.md).
- Open when tracing whether a derive helper, a textual macro, the prelude or a built-in attribute is chosen. [Expansion-time name resolution: macros and the order of scopes](macros.md).
- Open when E0659 reports that two `use m::*` lines provide the same name. [Ambiguities: names from several glob imports](ambiguous-names-from-glob-imports.md).
- Open when E0659 names an import inside a block or module and another candidate further out. [Ambiguities: glob imports against outer names](ambiguity-between-glob-imports-and-outer-names.md).
- Open when a re-exported macro shadows a `macro_rules` macro with the same name, or when such errors do not apply later on. [Ambiguities: macro reexports against textual macros](ambiguous-macro-reexports.md).
- Open when E0659 appears because a macro defines a name that also exists outside it. [Ambiguities: shadowing inside macro expansions](shadowing-inside-macro-expansions.md).
- Open when nested expansions of one macro clash, or a derive helper is named like `inline` or `non_exhaustive`. [Ambiguities: names from the same macro, and helpers that shadow built-in attributes](ambiguous-macro-names-and-built-in-attributes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
