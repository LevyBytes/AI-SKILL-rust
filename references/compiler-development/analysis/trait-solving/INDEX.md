# Trait solving

- Open when new to the current solver and asking what an obligation is and which part resolves it. [Trait resolution (old-style): concepts, selection, fulfillment and evaluation](trait-resolution-overview.md).
- Open when `select()` returns an ambiguity or picks an unexpected impl for an obligation. [Selection: candidate assembly and winnowing](selection-and-candidate-assembly.md).
- Open when an obligation is satisfied by a bound in the parameter environment instead of an impl. [`where` clauses as candidates in selection](where-clauses-in-selection.md).
- Open when an impl was selected but its trait arguments still mismatch the obligation and raise a type error. [Confirmation: unifying output type parameters](confirmation.md).
- Open when each monomorphized method call must resolve to one particular impl. [Selection during codegen: `codegen_select_candidate`](selection-during-codegen.md).
- Open when an impl for `Foo<&'static isize>` is tested against a `for<'a> Foo<&'a isize>` bound. [Higher-ranked trait bounds: matching and placeholder leaks](hrtb-matching-and-placeholder-leaks.md).
- Open when where clauses of an impl selected for a `for<'a>` bound still mention its placeholder. [Higher-ranked trait obligations: nested impl obligations](higher-ranked-trait-obligations.md).
- Open when results are replayed for types with inference variables, or depend on the where clauses in scope. [Caching trait selection: local vs global cache](caching-trait-selection.md).
- Open when a function assumes `T: 'a` without writing it, or `inferred_outlives_of` and `assumed_wf_types` matter. [Implied bounds: explicit and implicit](implied-bounds.md).
- Open when overlapping impls with `default` items are placed in a hierarchy and the most specific one is chosen. [Specialization: the specialization graph](specialization.md).
- Open when a smart pointer converts to a slice or `dyn Trait`, or one trait object upcasts to its supertrait. [`CoerceUnsized` and `Unsize`: unsizing and trait upcasting](coerce-unsized-and-unsize.md).
- Open when asking why `T: Foo<AssocA = u32>` is lowered to several clauses instead of one. [Having separate `Trait` and `Projection` bounds](separate-trait-and-projection-bounds.md).
- Open when working on the new solver: evaluation, caching, candidate choice, invariants or opaque types. [Next-gen trait solving](next-gen-trait-solving/INDEX.md).
- Open when the logic behind trait queries is needed: Horn clauses, goals, canonical queries. [Chalk-based trait solving](chalk-based-trait-solving/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
