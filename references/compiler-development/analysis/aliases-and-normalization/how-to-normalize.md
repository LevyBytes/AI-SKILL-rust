# How to normalize: entry points inside and outside the trait solver

When interfacing with the type system, it will often be the case that it's necessary to request a type be normalized.
There are a number of different entry points to the underlying normalization logic,
and each entry point should only be used in specific parts of the compiler.

An additional complication is that the compiler is currently undergoing a transition from the old trait solver to the new trait solver.
As part of this transition, our approach to normalization in the compiler has changed somewhat significantly,
resulting in some normalization entry points being "old solver only" slated for removal in the long-term once the new solver has stabilized.
The transition can be tracked via the [WG-trait-system-refactor label](https://github.com/rust-lang/rust/labels/WG-trait-system-refactor) on GitHub.

Here is a rough overview of the different entry points to normalization in the compiler:

- `infcx.at.structurally_normalize`
- `infcx.at.(deeply_)?normalize`
- `infcx.query_normalize`
- `tcx.normalize_erasing_regions`
- `traits::normalize_with_depth(_to)`
- `EvalCtxt::structurally_normalize`

## Outside of the trait solver

The [`InferCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/infer/struct.InferCtxt.html) type exposes the "main" ways to normalize during analysis:
[`normalize`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/infer/at/struct.At.html#method.normalize), [`deeply_normalize`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/traits/normalize/trait.NormalizeExt.html#tymethoz), and [`structurally_normalize`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/traits/trait.StructurallyNormalizeExt.html#tymethod.structurally_normalize_ty).
These functions are often wrapped and re-exposed on various `InferCtxt` wrapper types,
such as [`FnCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/fn_ctxt/struct.FnCtxt.html) or [`ObligationCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/traits/struct.ObligationCtxt.html),
with minor API tweaks to handle some arguments or parts of the return type automatically.

### Structural `InferCtxt` normalization

[`infcx.at.structurally_normalize`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/traits/trait.StructurallyNormalizeExt.html#tymethod.structurally_normalize_ty) exposes structural normalization that is able to handle inference variables and regions.
It should generally be used whenever inspecting the kind of a type.

Inside of HIR Typeck,
there is a related method of normalization, [`fcx.structurally_resolve`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/fn_ctxt/struct.FnCtxt.html#method.structurally_resolve_type),
which will error if the type being resolved is an unresolved inference variable.
When the new solver is enabled, it will also attempt to structurally normalize the type.

Due to this, there is a pattern in HIR typeck where a type is first normalized via `normalize` (only normalizing in the old solver),
and then `structurally_resolve`'d (only normalizing in the new solver).
This pattern should be preferred over calling `structurally_normalize` during HIR typeck as `structurally_resolve` will attempt to make inference progress by evaluating goals,
whereas `structurally_normalize` does not.

### Deep `InferCtxt` normalization

#### `infcx.at.(deeply_)?normalize`

There are two ways to deeply normalize with an `InferCtxt`, `normalize` and `deeply_normalize`.
The reason for this is that `normalize` is a "legacy" normalization entry point used only by the old solver,
whereas `deeply_normalize` is intended to be the long term way to deeply normalize.
Both of these methods can handle regions.

When the new solver is stabilized,
the `infcx.at.normalize` function will be removed,
and everything will have been migrated to the new deep or structural normalization methods.
For this reason, the `normalize` function is a no-op under the new solver,
making it suitable only when the old solver needs normalization but the new solver does not.

Using `deeply_normalize` will result in errors being emitted when encountering ambiguous aliases[^2] as it is not possible to support normalizing *all* ambiguous aliases to inference variables[^3].
`deeply_normalize` should generally only be used in cases where we do not expect to encounter ambiguous aliases,
for example, when working with types from item signatures.

#### `infcx.query_normalize`

[`infcx.query_normalize`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/infer/at/struct.At.html#method.query_normalize) is very rarely used;
it has almost all the same restrictions as `normalize_erasing_regions` (cannot handle inference variables, no diagnostics support),
with the main difference being that it retains lifetime information.
For this reason, `normalize_erasing_regions` is the better choice in almost all circumstances,
as it is more efficient due to caching lifetime-erased queries.

In practice, `query_normalize` is used for normalization in the borrow checker, and elsewhere as a performance optimization over `infcx.normalize`.
Once the new solver is stabilized,
it is expected that `query_normalize` can be removed from the compiler as the normalization implementation of the new solver should be performant enough for it to not be a performance regression.

#### `tcx.normalize_erasing_regions`

[`normalize_erasing_regions`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html#method.normalize_erasing_regions) is generally used by parts of the compiler that are not doing type system analysis.
This normalization entry point does not handle inference variables, lifetimes, or any diagnostics.
Lints and codegen make heavy use of this entry point as they typically are working with fully inferred aliases that can be assumed to be well formed
(or at least, are not responsible for erroring on).

## Inside of the trait solver

[`traits::normalize_with_depth(_to)`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/traits/normalize/fn.normalize_with_depth.html) and [`EvalCtxt::structurally_normalize`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_next_trait_solver/solve/struct.EvalCtxt.html#method.structurally_normalize_term) are only used by the internals of the trait solvers (old and new respectively).
It is effectively a raw entry point to the internals of how normalization is implemented by each trait solver.
Other normalization entry points cannot be used from within the internals of trait solving as it wouldn't handle goal cycles and recursion depth correctly.

[^2]: There is a subtle difference in how ambiguous aliases in binders are handled between old and new solver. In the old solver we fail to error on some ambiguous aliases inside of higher ranked types whereas the new solver correctly errors.
[^3]: Ambiguous aliases inside of binders cannot be normalized to inference variables, this will be covered more later.

Source: [`normalization`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/normalization.md#how-to-normalize).
