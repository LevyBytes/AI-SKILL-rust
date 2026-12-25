# Coercion pitfalls: probes, never-to-any, subtyping fallback and extra constraints

## Cautionary notes

### Probes

Care should be taken when coercing from inside of a probe as both one-to-one coercions and LUB coercions have side effects that can't be rolled back by a probe.

LUB coercions will emit error when a coercion step fails, this makes it entirely suitable for use inside of probes.

1-to-1 and LUB coercions will both apply *adjustments* to the coerced expressions on success.
This means that if inside of a probe and an attempt to coerce succeeds,
then the probe must not rollback anything.

It's therefore correct to wrap a [`FnCtxt::coerce`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/fn_ctxt/struct.FnCtxt.html#method.coerce) call inside of a [`commit_if_ok`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_infer/infer/struct.InferCtxt.html#method.commit_if_ok), but would be wrong to do so if returning `Err` after the coerce call.
It would also be wrong to call `FnCtxt::coerce` from within a [`probe`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_infer/infer/struct.InferCtxt.html#method.probe).

[`CoerceMany`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/coercion/struct.CoerceMany.html) should never be used from within a `probe` or `commit_if_ok`.

### Never-to-Any coercions

Coercing from the never type (`!`) to an inference variable will result in a [`NeverToAny`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/adjustment/enum.Adjust.html#variant.NeverToAny) coercion with a target type of the inference variable.
This is subtly different from *unifying* the inference variable with the never type.

Unifying some infer var `?x` with `!` requires that `?x` actually be *equal* to `!`.
However, a `NeverToAny` coercion allows for `?x` to be inferred to any possible type.

This distinction means that in cases where the initial lub ty of a coercion is an inference variable (e.g. there's no [`Expectation`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/expectation/enum.Expectation.html) to use for the initial lub ty), it's still important to use a coercion instead of subtyping.

See PR [#147834](https://github.com/rust-lang/rust/pull/147834) which fixes a bug where we were incorrectly inferring things to the never type instead of going through a coercion.

### Fallback to subtyping

Even though subtyping is not a coercion, both [`FnCtxt::coerce`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/fn_ctxt/struct.FnCtxt.html#method.coerce) and [`CoerceMany::coerce`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/coercion/struct.CoerceMany.html#method.coerce)/[`coerce_forced_unit`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/coercion/struct.CoerceMany.html#method.coerce_forced_unit) are able to succeed due to subtyping.

For one-to-one coercions we will try to enforce the source type is a subtype of the target type.
For LUB coercions we will try to compute a type that is a supertype of all the existing types.

For example performing a one-to-one coercion of `?x` to `u32` will fallback to subtyping, inferring `?x eq u32`.
This means that when a coercion fails there's no need to attempt subtyping afterwards.

### Unnecessary inference constraints

Using types from [`Expectation`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/expectation/enum.Expectation.html)s as the initial lub ty can cause infer vars to be constrained by the types of the expressions participating in the LUB coercion.
This is not always desirable as these infer vars actually only need to be constrained by the final type of the LUB coercion.

```rust
fn foo<T>(_: T) {}

fn a() {}
fn b() {}

foo::<?x>(match my_bool {
    true => a,
    false => b,
})
```

Here we have a LUB coercion with the first expression being of type `FnDef(a)` and the second expression being of type `FnDef(b)`.
If we use `?x` as the initial lub ty of the LUB coercion then we would get the following behaviour:

- expression 1: infer `?x=FnDef(a)`
- expression 2: find a coercion lub between `FnDef(a), FnDef(b)` resulting in `fn() -> ()`
- the final type of the LUB coercion is `fn() -> ()`.
  equate `?x eq fn() -> ()`, where `?x` actually already has been inferred to `FnDef(a)`,
  so this is actually equating `FnDef(a) eq fn() -> ()` which does not hold

To avoid some (but not all) of these undesirable inference constraints,
if the `Expectation` for the LUB coercion is an inference variable then we won't use it as the initial lub ty.
Instead we create a new infer var, for example in the above code snippet,
we would actually make some new infer var `?y` for the initial lub ty instead of using `?x`.

- expression 1: infer `?y=FnDef(a)`
- expression 2: find a coercion lub between `FnDef(a), FnDef(b)` resulting in `fn() -> ()`
- the final type of the LUB coercion is `fn() -> ()`, infer `?x=fn() -> ()`

See [#140283](https://github.com/rust-lang/rust/pull/140283) for a case where we had undesirable inference constraints caused by not creating a new infer var.

This doesn't avoid unnecessary constraints in *all* cases, only the most common case of having an infer var as our `Expectation`.
In theory it would be desirable to avoid these constraints in all cases but it would be quite involved to do so.

Source: [`coercions`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/hir-typeck/coercions.md#cautionary-notes).
