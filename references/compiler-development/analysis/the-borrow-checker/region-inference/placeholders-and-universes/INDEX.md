# Placeholders and universes

- Open when a function taking `&'static u32` is passed where `for<'a> fn(&'a u32)` is expected. [Placeholders: subtyping of higher ranked function types](subtyping-with-placeholders.md).
- Open when asking what the index in `!1` means, or which lifetimes and types are visible before entering a `for<'b>` type. [What a universe is: the names in scope and the root universe](universes-and-the-names-in-scope.md).
- Open when asking why a variable from U0 cannot take the value `!1` and how a plain index replaces the tree. [Sibling universes, universes of inference variables and the counter](universes-of-inference-variables.md).
- Open when `V1: V2` crosses universes and must grow to `'static`, or a placeholder region ends up too large. [Placeholder region elements in outlives constraints and the final check](placeholder-elements-and-outlives.md).
- Open when wanting the inferred region values that make the chapter's first example an error. [Placeholder example: `fn(&'static u32)` against `for<'a> fn(&'a u32)`](example-static-argument.md).
- Open when checking why `for<'a> fn(&'a u32, &'a u32)` is a subtype of the version with `'b` and `'c`. [Placeholder example: one bound region against two parameters](example-two-parameters.md).
- Open when checking why adding `-> &'a u32` turns an accepted subtyping relation into an error. [Placeholder example: a bound region in the return type](example-return-type.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
