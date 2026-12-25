# Return-position `impl Trait` in traits (RPITIT)

- Open when wanting the history of the feature and the order of AST lowering, HIR ty lowering and typeck. [RPITIT: desugaring to associated types and its stages](desugaring-overview.md).
- Open when `in_trait` or `lifetime_mapping` on `hir::OpaqueTy` is read or written. [RPITIT: AST lowering](ast-lowering.md).
- Open when def-ids for the generated GATs are created and fed to queries on the trait or impl side. [RPITIT: HIR ty lowering and synthetic associated types](synthetic-associated-types.md).
- Open when the generated GAT has parameters flattened from the method and the opaque type. [RPITIT: `generics_of` for the trait and the impl](generics-of-for-trait-and-impl.md).
- Open when a query would cycle if fed eagerly and must detect that an associated type is synthetic. [RPITIT: `opt_rpitit_info` and `explicit_clauses_of`](opt-rpitit-info-and-explicit-clauses.md).
- Open when the lowered GAT mentions a method's argument types and must still pass WF checks. [RPITIT: `assumed_wf_types` and well-formedness checking](assumed-wf-types.md).
- Open when an impl method signature is compared with the trait's in `collect_return_position_impl_trait_in_trait_tys`. [RPITIT: the inference algorithm](inference-algorithm.md).
- Open when a provided method must see its projection normalize to the opaque type it returns. [RPITIT: type-checking a default trait body](default-trait-body.md).
- Open when a bug involves specialized trait methods or a projection that relates lifetimes too strictly. [RPITIT: specialization and missing variances](known-problems.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
