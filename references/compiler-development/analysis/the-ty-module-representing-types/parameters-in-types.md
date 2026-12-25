# Parameter `Ty`, `Const` and `Region`s inside generic items

## Parameter `Ty`/`Const`/`Region`s

When inside of generic items, types can be written that use in scope generic parameters, for example `fn foo<'a, T>(_: &'a Vec<T>)`.
In this specific case, the `&'a Vec<T>` type would be represented internally as:

```
TyKind::Ref(
  RegionKind::LateParam(DefId(foo), DefId(foo::'a), "'a"),
  TyKind::Adt(Vec, &[TyKind::Param("T", 0)])
)
```

There are three separate ways we represent usages of generic parameters:

- [`TyKind::Param`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.TyKind.html#variant.Param)/[`ConstKind::Param`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.ConstKind.html#variant.Param)/[`RegionKind::EarlyParam`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.RegionKind.html#variant.ReEarlyParam) for early bound generic parameters (note: all type and const parameters are considered early bound, see the [chapter on early vs late bound parameters](../early-vs-late-bound-parameters/chapter-scope-and-background-posts.md) for more information)
- [`TyKind::Bound`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.TyKind.html#variant.Bound)/[`ConstKind::Bound`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.ConstKind.html#variant.Bound)/[`RegionKind::Bound`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.RegionKind.html#variant.ReBound) for references to parameters introduced via higher ranked bounds or higher ranked types i.e. `for<'a> fn(&'a u32)` or `for<'a> T: Trait<'a>`. This is discussed in the [chapter on `Binder`s](../binders-and-higher-ranked-regions/binder-and-higher-ranked-regions.md).
- [`RegionKind::LateParam`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.RegionKind.html#variant.ReLateParam) for late bound lifetime parameters, `LateParam` is discussed in the [chapter on instantiating `Binder`s](../binders-and-higher-ranked-regions/instantiating-with-inference-variables.md).

This chapter only covers `TyKind::Param` `ConstKind::Param` and `RegionKind::EarlyParam`.

Source: [`param-ty-const-regions`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/ty-module/param-ty-const-regions.md).
