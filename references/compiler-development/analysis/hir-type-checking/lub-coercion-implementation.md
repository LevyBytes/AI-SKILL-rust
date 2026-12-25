# LUB coercion implementation: `CoerceMany`, `try_find_coercion_lub` and `use_lub`

## How does `CoerceMany` work

[`CoerceMany`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/coercion/struct.CoerceMany.html) works by repeatedly taking the current lub ty and some new source type,
and computing a new lub ty which both types can coerce to.
The core logic of taking a pair of types and computing some new third type can be found in [`try_find_coercion_lub`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/fn_ctxt/struct.FnCtxt.html#method.try_find_coercion_lub).

```rust
fn foo() {}
fn bar() {}

let a = match my_bool {
    true => foo,
    true if other_bool => foo,
    false => bar,
}
```

In this example, when type checking the `match` expression, a LUB coercion is performed.
This LUB coercion starts out with an initial lub ty of some inference variable `?x` due to the let statement having no known type.

There are three expressions that participate in this LUB coercion.
The first expression of a LUB coercion is special;
instead of computing a new type with the existing initial lub ty,
we coerce directly from the first expression to the initial lub ty.

1. After type checking `true => foo,` we wind up with the type `FnDef(Foo)`.
   We then call [`CoerceMany::coerce`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/coercion/struct.CoerceMany.html#method.coerce),
   which will perform a one-to-one coercion of `FnDef(Foo)` to `?x`.
   This infers `?x=FnDef(Foo)` giving us a new lub ty for the LUB coercion.
2. After type checking `true if other_bool => foo,` we once again wind up with the type `FnDef(Foo)`.
   We'll then call `CoerceMany::coerce` which will attempt to compute a new lub ty from our previous lub ty (`FnDef(Foo)`) and the type of this expression (`FnDef(Foo)`).
   This gives us a lub ty of `FnDef(Foo)`.
3. After type checking `false => bar,` we'll wind up with the type `FnDef(Bar)`.
   We'll then call `CoerceMany::coerce` which will attempt to compute a new lub ty from our previous lub ty (`FnDef(Foo)`) and the type of this expression (`FnDef(Bar)`).
   In this case we get the type `fn() -> ()` as we choose to coerce both function item types to a function pointer.

This gives us a final type for the LUB coercion of `fn() -> ()`.

## How does `try_find_coercion_lub` work

There are three ways that we can compute a new lub ty for a LUB coercion:

1. Coerce both the current lub ty and the new type to a function pointer
2. Coerce the current lub ty to the new type (or vice versa)
3. Compute a mutual supertype of the current lub ty and the new type

Unfortunately the actual implementation obfuscates this a fair amount.

Computing a mutual supertype happens implicitly due to reusing the logic for one-to-one coercions which already handles subtyping if coercing fails.

Additionally when trying to coerce both the current lub ty and the new type to function pointers we eagerly try to compute a mutual supertype to avoid unnecessary coercions.

There is likely room for improving the structure of this function to make it more closely align with the conceptual model.

## `use_lub` field in one-to-one coercions

The implementation of one-to-one coercions is reused as part of LUB coercions.

It would be wrong for LUB coercions to use one way subtyping when relating signatures,
or falling back to subtyping in the case of no coercions being possible.
Instead, we want to compute a mutual supertype of the two types.

The `use_lub` field on [`Coerce`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/coercion/struct.Coerce.html) exists to toggle whether to perform normal subtyping (in the case of a one-to-one coercion),
or whether to compute a mutual supertype (in the case of a LUB coercion).

## Lubbing

In theory,
computing a mutual supertype should be as simple as creating some new infer var `?mutual_sup`,
and then requiring `lub_ty <: ?mutual_sup` and `new_ty <: ?mutual_sup`.
In reality, LUB coercions use a special [`TypeRelation`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_infer/infer/canonical/ir/relate/trait.TypeRelation.html), [`LatticeOp`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_infer/infer/relate/lattice/struct.LatticeOp.html).

This is primarily to work around subtyping/generalization for higher ranked types being fairly broken.
Unlike normal subtyping, when encountering higher ranked types,
the lub type relation will switch to invariance.

This enforces that the binders of the higher ranked types are equivalent which avoids the need to pick a "most general" binder, which would be quite difficult to do.

It also avoids the process of computing a mutual supertype being *order dependent*. Given the types `a` and `b`, it may be nice if computing the mutual supertype of `a` and `b` would yield the same result as computing the mutual supertype of `b` and `a`.

The current issues with higher ranked types and subtyping would cause this property to not hold if we were to use the naive method of computing a mutual supertype.

Coercions being turned into explicit MIR operations during MIR building means that the process of computing the final type of a LUB coercion only occurs during HIR typeck.
This also means the behaviour of computing a mutual supertype only matters for type inference, and is not soundness relevant.

Source: [`coercions`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/hir-typeck/coercions.md#how-does-coercemany-work).
