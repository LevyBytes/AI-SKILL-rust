# HIR identifiers, operations and bodies: `DefId`, `HirId` and `BodyId`

## Identifiers in the HIR

The HIR uses a bunch of different identifiers that coexist and serve different purposes.

- A [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html), as the name suggests, identifies a particular definition, or top-level
  item, in a given crate.
  It is composed of two parts: a [`CrateNum`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.CrateNum.html) which identifies
  the crate the definition comes from, and a [`DefIndex`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefIndex.html) which identifies the definition
  within the crate.
  Unlike [`HirId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/struct.HirId.html)s, there isn't a [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html) for every expression, which
  makes them more stable across compilations.

- A [`LocalDefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.LocalDefId.html) is basically a [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html) that is known to come from the current crate.
  This allows us to drop the [`CrateNum`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.CrateNum.html) part, and use the type system to ensure that
  only local definitions are passed to functions that expect a local definition.

- A [`HirId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/struct.HirId.html) uniquely identifies a node in the HIR of the current crate.
  It is composed of two parts:
  an `owner` and a `local_id` that is unique within the `owner`.
  This combination makes for more stable values which are helpful for incremental compilation.
  Unlike [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html)s, a [`HirId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/struct.HirId.html) can refer to [fine-grained entities](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/enum.Node.html) like expressions,
  but stays local to the current crate.

- A [`BodyId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/struct.BodyId.html) identifies a HIR [`Body`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/struct.Body.html) in the current crate.
  It is currently only a wrapper around a [`HirId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/struct.HirId.html).
  For more info about HIR bodies, please refer to the
  [HIR chapter](#hir-bodies).

These identifiers can be converted into one another through the `TyCtxt`.

## HIR Operations

Most of the time when you are working with the HIR, you will do so via `TyCtxt`.
It contains a number of methods, defined in the `hir::map` module and
mostly prefixed with `hir_`, to convert between IDs of various kinds and to
lookup data associated with a HIR node.

For example, if you have a [`LocalDefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.LocalDefId.html), and you would like to convert it
to a [`HirId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/struct.HirId.html), you can use [`tcx.local_def_id_to_hir_id(def_id)`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html#method.local_def_id_to_hir_id).
You need a `LocalDefId`, rather than a `DefId`, since only local items have HIR nodes.

Similarly, you can use [`tcx.hir_node(n)`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html#method.hir_node) to lookup the node for a
[`HirId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/struct.HirId.html).
This returns a `Option<Node<'hir>>`, where [`Node`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/enum.Node.html) is an enum
defined in the map.
By matching on this, you can find out what sort of
node the `HirId` referred to and also get a pointer to the data
itself. Often, you know what sort of node `n` is – e.g. if you know
that `n` must be some HIR expression, you can do
[`tcx.hir_expect_expr(n)`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html#method.expect_expr), which will extract and return the
[`&hir::Expr`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/struct.Expr.html), panicking if `n` is not in fact an expression.

Finally, you can find the parents of nodes, via
calls like [`tcx.parent_hir_node(n)`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html#method.parent_hir_node).

## HIR Bodies

A [`rustc_hir::Body`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/struct.Body.html) represents some kind of executable code, such as the body
of a function/closure or the definition of a constant.
Bodies are associated with an **owner**, which is typically some kind of item
(e.g. an `fn()` or `const`), but could also be a closure expression
(e.g. `|x, y| x + y`). You can use the `TyCtxt` to find the body
associated with a given def-id ([`hir_maybe_body_owned_by`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html#method.hir_maybe_body_owned_by)) or to find
the owner of a body ([`hir_body_owner_def_id`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html#method.hir_body_owner_def_id)).

Source: [`hir`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/hir.md#identifiers-in-the-hir).
