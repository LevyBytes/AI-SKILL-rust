# Instantiating `Binder`s with `ReLateParam`

## Instantiating with `ReLateParam`

As discussed in [the chapter about representing types](../the-ty-module-representing-types/parameters-in-types.md), `RegionKind` has two variants for representing generic parameters, `ReLateParam` and `ReEarlyParam`.
`ReLateParam` is conceptually a `Placeholder` that is always in the root universe (`U0`).
It is used when instantiating late bound parameters of functions/closures while inside of them.
Its actual representation is relatively different from both `ReEarlyParam` and `RePlaceholder`:

- A `DefId` for the item that introduced the late bound generic parameter
- A [`BoundRegionKind`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.BoundRegionKind.html) which either specifies the `DefId` of the generic parameter and its name (via a `Symbol`), or that this placeholder is representing the anonymous lifetime of a `Fn`/`FnMut` closure's self borrow.
  There is also a variant for `BrAnon` but this is not used for `ReLateParam`.

For example, given the following code:

```rust,ignore
impl Trait for Whatever {
    fn foo<'a>(a: &'a u32) -> &'a u32 {
        let b: &'a u32 = a;
        b
    }
}
```

the lifetime `'a` in the type `&'a u32` in the function body would be represented as:

```
ReLateParam(
    {impl#0}::foo,
    BoundRegionKind::BrNamed({impl#0}::foo::'a, "'a")
)
```

In this specific case of referencing late bound generic parameters of a function from inside the body,
this is done implicitly during `hir_ty_lowering`,
rather than explicitly when instantiating a `Binder` somewhere.
In some cases however, we do explicitly instantiate a `Binder` with `ReLateParam`s.

Generally, whenever we have a `Binder` for late bound parameters on a function/closure,
and we are conceptually inside of the binder already,
we use [`liberate_late_bound_regions`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/context/struct.TyCtxt.html#method.liberate_late_bound_regions) to instantiate it with `ReLateParam`s.
That makes this operation the `Binder` equivalent to `EarlyBinder`'s `instantiate_identity`.

As a concrete example, accessing the signature of a function we are type checking will be represented as `EarlyBinder<Binder<FnSig>>`.
As we are already "inside" of these binders, we would call `instantiate_identity` followed by `liberate_late_bound_regions`.

Source: [`instantiating-binders`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/ty-module/instantiating-binders.md#instantiating-with-relateparam).
