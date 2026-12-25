# Variance constraints, dependency graph and where clauses

If I have a struct or enum with where clauses:

```rust,ignore
struct Foo<T: Bar> { ... }
```

You might wonder whether the variance of `T` with respect to `Bar` affects the
variance `T` with respect to `Foo`.
I claim no.
The reason: assume that `T` is invariant with respect to `Bar` but covariant with respect to `Foo`.
And then we have a `Foo<X>` that is upcast to `Foo<Y>`, where `X <: Y`.
However, while `X : Bar`, `Y : Bar` does not hold.
In that case, the upcast will be illegal,
but not because of a variance failure, but rather because the target type
`Foo<Y>` is itself just not well-formed.
Basically, we get to assume well-formedness of all types involved before considering variance.

## Dependency graph management

Because variance is a whole-crate inference, its dependency graph
can become quite muddled if we are not careful.
To resolve this, we refactor into two queries:

- `crate_variances` computes the variance for all items in the current crate.
- `variances_of` accesses the variance for an individual reading; it
  works by requesting `crate_variances` and extracting the relevant data.

If you limit yourself to reading `variances_of`, your code will only
depend then on the inference of that particular item.

Ultimately, this setup relies on the [red-green algorithm](../../high-level-compiler-architecture/queries-demand-driven-compilation/incremental-compilation/basic-red-green-algorithm.md).
In particular,
every variance query effectively depends on all type definitions in the entire
crate (through `crate_variances`), but since most changes will not result in a
change to the actual results from variance inference, the `variances_of` query
will wind up being considered green after it is re-evaluated.

Source: [`variance`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/variance.md#constraints).
