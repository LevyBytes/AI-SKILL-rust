# Variance of type and lifetime parameters

For a more general background on variance, see the [background](../../mir-to-binaries/background-topics/free-variables-de-bruijn-and-variance.md) appendix.

During type checking, we must infer the variance of type and lifetime parameters.
The algorithm is taken from Section 4 of the paper ["Taming the
Wildcards: Combining Definition- and Use-Site Variance"](https://people.cs.umass.edu/~yannis/variance-extended2011.pdf) published in
PLDI'11 and written by Altidor et al., and hereafter referred to as The Paper.

This inference is explicitly designed *not* to consider the uses of types within code.
To determine the variance of type parameters defined on type `X`,
we only consider the definition of the type `X` and the definitions of any types it references.

We only infer variance for type parameters found on *data types* like structs and enums.
In these cases, there is a fairly straightforward explanation for what variance means.
The variance of the type or lifetime parameters defines whether `T<A>` is a subtype of `T<B>`
(`T<'a>` and `T<'b>` respectively)
based on the relationship of `A` and `B` (`'a` and `'b` respectively).

We do not infer variance for type parameters found on traits, functions, or impls.
Variance on trait parameters can indeed make sense
(and we used to compute it) but it is actually rather subtle in
meaning and not that useful in practice, so we removed it.
See the [addendum](object-types-and-traits.md) for some details.
Variances on function/impl parameters, on the other hand,
doesn't make sense because these parameters are instantiated and then forgotten;
they don't persist in types or compiled byproducts.

> **Notation**
>
> We use the notation of The Paper throughout this chapter:
>
> - `+` is _covariance_.
> - `-` is _contravariance_.
> - `*` is _bivariance_.
> - `o` is _invariance_.

Source: [`variance`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/variance.md).
