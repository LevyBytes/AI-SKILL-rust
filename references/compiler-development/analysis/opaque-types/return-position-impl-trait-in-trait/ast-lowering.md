# RPITIT: AST lowering

AST lowering for RPITITs is almost the same as lowering RPITs.
We still lower them as
[`hir::ItemKind::OpaqueTy`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/struct.OpaqueTy.html).
The two differences are that:

We record `in_trait` for the opaque.
This will signify that the opaque is an RPITIT for HIR ty lowering,
diagnostics that deal with HIR, etc.

We record `lifetime_mapping`s for the opaque type, described below.

## Aside: Opaque lifetime duplication

*All opaques* (not just RPITITs) end up duplicating their captured
lifetimes into new lifetime parameters local to the opaque.
The main reason we do this is because RPITs need to be able to "reify"[^1] any
captured late-bound arguments, or make them into early-bound ones.
This is so they can be used as generic args for the opaque, and later to
instantiate hidden types.
Since we don't know which lifetimes are early- or late-bound during AST lowering,
we just do this for all lifetimes.

The main addition for RPITITs is that during lowering we track the
relationship between the captured lifetimes and the corresponding
duplicated lifetimes in an additional field,
[`OpaqueTy::lifetime_mapping`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/struct.OpaqueTy.html#structfield.lifetime_mapping).
We use this lifetime mapping later on in `clauses_of` to install
bounds that enforce equality between these duplicated lifetimes and
their source lifetimes in order to properly typecheck these GATs, which will be discussed below.

### Note

It may be better if we were able to lower without duplicates and for
that I think we would need to stop distinguishing between early and late bound lifetimes.
So we would need a solution like [Account for late-bound lifetimes in generics
#103448](https://github.com/rust-lang/rust/pull/103448) and then also a
PR similar to [Inherit function lifetimes for impl-trait
#103449](https://github.com/rust-lang/rust/pull/103449).

[^1]: This is compiler-errors terminology, I'm not claiming it's accurate :^)

Source: [`return-position-impl-trait-in-trait`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/return-position-impl-trait-in-trait.md#ast-lowering).
