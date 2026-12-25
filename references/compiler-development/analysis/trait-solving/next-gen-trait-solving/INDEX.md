# Next-gen trait solving

- Open when starting on `rustc_trait_selection/solve` and asking what the solver takes in and returns. [Trait solving (new): goals, param env and certainty](core-concepts.md).
- Open when following `evaluate_root_goal` through candidates to a result, or meeting the solver's design patterns. [The new solver: evaluating goals with `EvalCtxt`](evaluating-goals.md).
- Open when goals that differ only in inference variables should share one cached proof. [Canonicalization in the new solver: queries and `ExternalConstraints`](canonicalization.md).
- Open when a goal's result is stored in or read from `SearchGraph`, also when it was computed inside a cycle. [Caching in the new trait solver: the global cache and cycles](caching-and-cycles.md).
- Open when a goal depends on itself and the solver must decide whether the cycle holds. [Coinduction](coinduction/INDEX.md).
- Open when code needs to know why a goal failed or was ambiguous through `ProofTreeVisitor`. [Proof trees and debugging the solver](proof-trees.md).
- Open when the new solver has several ways to prove or normalize a goal and picks one by source. [Candidate preference](candidate-preference/INDEX.md).
- Open when the next-generation solver relates, defines or normalizes `impl Trait` types. [Opaque types in the new solver](opaque-types/INDEX.md).
- Open when a solver change must preserve properties that codegen, borrowck or soundness rely on. [Invariants of the type system](invariants-of-the-type-system/INDEX.md).
- Open when code behaves differently under the old and new trait system implementations. [Significant changes and quirks of the new solver](differences-from-the-old-solver.md).
- Open when a change to the solver or `rustc_type_ir` must also work for the language server. [Sharing the trait solver with rust-analyzer](rust-analyzer-sharing/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
