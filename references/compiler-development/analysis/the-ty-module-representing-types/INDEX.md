# The `ty` module: representing types

- Open when choosing between the compiler's two kinds of `Ty`, one for written syntax and one for meaning. [`ty::Ty` vs `rustc_hir::Ty`: how HIR types and `ty::Ty` differ](ty-vs-hir-ty.md).
- Open when tracing what `lower_ty` in `hir_ty_lowering` is for, or why two written types or an alias end up as one semantic type. [When HIR types are lowered to `ty::Ty`, and how semantics drive the two](lowering-order-and-semantics.md).
- Open when writing compiler code that builds a type through `tcx` or needs the usual `use ty::{self, Ty, TyCtxt}`. [`ty::Ty` implementation, allocation with `new_*` and import conventions](creating-and-importing-types.md).
- Open when two types must be tested for equality while inference variables or regions are involved. [Comparing types: `==` on interned types vs `infcx`](comparing-types.md).
- Open when matching on the kind of a type, or reading debug output such as `T/#0`, `?0`, `^0_2` or `!0`. [`ty::TyKind` variants and their shorthand syntax](ty-kind-variants-and-shorthand.md).
- Open when compiler code must produce an error type without causing cascading messages or breaking its invariant. [Type errors: `TyKind::Error` and `ErrorGuaranteed`](type-errors.md).
- Open when working with a struct, enum or union type and its `(AdtDef, args)` pair. [ADTs: `TyKind::Adt`, `AdtDef` and why fields are not substituted](adt-representation.md).
- Open when building or indexing the type, const and lifetime arguments of a method inside a generic impl. [`GenericArgs`: the argument list and nested generic args](generic-args.md).
- Open when a type mentions in-scope generics and appears as `Param`, `EarlyParam` or `LateParam`. [Parameter `Ty`, `Const` and `Region`s inside generic items](parameters-in-types.md).
- Open when a parameter index such as `("T", 0)` is matched against `ty::Generics` or a `GenericArgs` list. [`TyKind::Param` and `ConstKind::Param`: names and indices](ty-and-const-param-indices.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
