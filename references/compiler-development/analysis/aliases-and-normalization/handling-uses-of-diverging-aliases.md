# Handling uses of diverging aliases

Diverging aliases, like ambiguous aliases, are normalized to inference variables.
As normalizing diverging aliases results in trait solver cycles, it always results in an error in the old solver.
In the new solver, it only results in an error if we wind up requiring all goals to hold in the current context.
As an example, normalizing diverging aliases during HIR typeck will result in an error in both solvers.

Alias well formedness doesn't require that the alias doesn't diverge[^4].
This means that checking an alias is well formed isn't sufficient to cause an error to be emitted for diverging aliases;
actually, attempting to normalize the alias is required.

Erroring on diverging aliases being a side effect of normalization means that it is very *arbitrary* whether we actually emit an error,
and it also differs between the old and new solver as we now normalize in less places.

An example of the ad-hoc nature of erroring on diverging aliases causing "problems":

```rust
trait Trait {
    type Diverges<D: Trait>;
}

impl<T> Trait for T {
    type Diverges<D: Trait> = D::Diverges<D>;
}

struct Bar<T: ?Sized = <u8 as Trait>::Diverges<u8>>(Box<T>);
```

In this example, a diverging alias is used,
but we happen to not emit an error as we never explicitly normalize the defaults of generic parameters.
If the `?Sized` opt out is removed,
then an error is emitted because we wind up normalizing a `<u8 as Trait>::Diverges<u8>: Sized` goal,
which as a side effect results in erroring about the diverging alias.

Const aliases differ from type aliases a bit here;
well formedness of const aliases requires that they can be successfully evaluated (via [`ConstEvaluatable`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.ClauseKind.html#variant.ConstEvaluatable) goals).
This means that simply checking well formedness of const arguments is sufficient to error if they would fail to evaluate.
It is somewhat unclear whether it would make sense to adopt this for type aliases too,
or if const aliases should stop requiring this for well formedness[^5].

[^4]: As checking aliases are non-diverging cannot be done until they are fully concrete, this would either imply that we cant check aliases are well formed before codegen/const-evaluation or that aliases would go from being well-formed to not well-formed after monomorphization.
[^5]: Const aliases certainly wouldn't be *less* sound than type aliases if we stopped doing this

Source: [`normalization`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/normalization.md#handling-uses-of-diverging-aliases).
