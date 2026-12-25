# The variance inference algorithm

## The algorithm

The basic idea is quite straightforward.
We iterate over the types defined and, for each use of a type parameter `X`, accumulate a
constraint indicating that the variance of `X` must be valid for the variance of that use site.
We then iteratively refine the variance of `X` until all constraints are met.
There is *always* a solution, because at
the limit we can declare all type parameters to be invariant and all constraints will be satisfied.

As a simple example, consider:

```rust,ignore
enum Option<A> { Some(A), None }
enum OptionalFn<B> { Some(|B|), None }
enum OptionalMap<C> { Some(|C| -> C), None }
```

Here, we will generate the constraints:

```text
1. V(A) <= +
2. V(B) <= -
3. V(C) <= +
4. V(C) <= -
```

These indicate that (1) the variance of A must be at most covariant;
(2) the variance of B must be at most contravariant; and (3, 4) the
variance of C must be at most covariant *and* contravariant.
All of these results are based on a variance lattice defined as follows:

```text
   *      Top (bivariant)
-     +
   o      Bottom (invariant)
```

Based on this lattice, the solution `V(A)=+`, `V(B)=-`, `V(C)=o` is the optimal solution.
Note that there is always a naive solution which just declares all variables to be invariant.

You may be wondering why fixed-point iteration is required.
The reason is that the variance of a use site may itself be a function of the
variance of other type parameters.
In full generality, our constraints take the form:

```text
V(X) <= Term
Term := + | - | * | o | V(X) | Term x Term
```

Here the notation `V(X)` indicates the variance of a type/region
parameter `X` with respect to its defining class.
`Term x Term` represents the "variance transform" as defined in the paper:

>  If the variance of a type variable `X` in type expression `E` is `V2`
  and the definition-site variance of the corresponding type parameter
  of a class `C` is `V1`, then the variance of `X` in the type expression
  `C<E>` is `V3 = V1.xform(V2)`.

Source: [`variance`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/variance.md#the-algorithm).
