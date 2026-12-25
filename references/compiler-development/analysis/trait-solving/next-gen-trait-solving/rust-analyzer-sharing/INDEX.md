# Sharing the trait solver with rust-analyzer

- Open when asking which compiler crates are published for the language server and what limits that puts on them. [rust-analyzer: shared crates, the `rustc_type_ir` layer and plans](shared-crates-and-type-ir.md).
- Open when the solver needs a new operation on types that both implementations must provide. [rust-analyzer: `Interner`, `inherent`, `InferCtxtLike` and `SolverDelegate`](interner-and-delegate-traits.md).
- Open when a `rustc_type_ir` struct must be traversed, and two similarly named visiting systems exist. [rust-analyzer: `TypeVisitable_Generic` and `GenericTypeVisitable` derives](visitable-derives.md).
- Open when a `rustc_type_ir` struct is folded or moved to another interner, or a field needs an exemption. [rust-analyzer: `TypeFoldable_Generic` and `Lift_Generic` derives](foldable-and-lift-derives.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
