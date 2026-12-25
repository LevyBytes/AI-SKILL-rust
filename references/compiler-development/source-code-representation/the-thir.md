# The THIR: typed bodies between HIR and MIR

The THIR ("Typed High-Level Intermediate Representation"), previously called HAIR for
"High-Level Abstract IR", is another IR used by rustc that is generated after
[type checking](../analysis/hir-type-checking/type-collection-and-body-checking.md). It is (as of  January 2024) used for
[MIR construction](the-mir-mid-level-ir/construction-and-unpack.md), [exhaustiveness checking](../analysis/pattern-and-exhaustiveness-checking/pattern-usefulness.md), and [unsafety checking](../analysis/unsafety-checking.md).

As the name might suggest, the THIR is a lowered version of the [HIR](the-hir-high-level-ir/the-hir-and-the-crate-type.md) where all
the types have been filled in, which is possible after type checking has completed.
But it has some other interesting features that distinguish it from the HIR:

- Like the MIR, the THIR only represents bodies, i.e. "executable code"; this includes
  function bodies, but also `const` initializers, for example.
  Specifically, all [body owners](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/enum.BodyOwnerKind.html) have THIR created.
  Consequently, the THIR has no representation for items like `struct`s or `trait`s.

- Each body of THIR is only stored temporarily and is dropped as soon as it's no longer
  needed, as opposed to being stored until the end of the compilation process (which
  is what is done with the HIR).

- Besides making the types of all nodes available, the THIR also has additional
  desugaring compared to the HIR.
  For example, automatic references and dereferences
  are made explicit, and method calls and overloaded operators are converted into
  plain function calls.
  Destruction scopes are also made explicit.

- Statements, expressions, match arms, blocks, and parameters are stored separately.
  For example,
  statements in the `stmts` array reference expressions by their index (represented as a
  [`ExprId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/thir/struct.ExprId.html)) in the `exprs` array.

The THIR lives in [`rustc_mir_build::thir`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_mir_build/thir/index.html).
To construct a [`thir::Expr`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/thir/struct.Expr.html),
you can use the [`thir_body`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/context/struct.TyCtxt.html#method.thir_body) function, passing in the memory arena where the THIR
will be allocated.
Dropping this arena will result in the THIR being destroyed,
which is useful to keep peak memory in check.
Having a THIR representation of
all bodies of a crate in memory at the same time would be very heavy.

You can get a debug representation of the THIR by passing the `-Zunpretty=thir-flat` flag
to `rustc`.

To demonstrate, let's use the following example:

```rust
fn main() {
    let x = 1 + 2;
}
```

Here is how that gets represented in THIR (as of  Jul 2026):

The full example is in [the-thir-example.rs](../../../assets/compiler-development/the-thir-example.rs), 160 lines. It is marked `no_run` upstream.

Source: [`thir`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/thir.md).
