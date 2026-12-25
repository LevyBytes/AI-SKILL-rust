# RPITIT: `generics_of` for the trait and the impl

## `generics_of` for the trait

The GAT for an RPITIT conceptually inherits the same generics as the RPIT it comes from.
However, instead of having the method as the generics' parent, the trait is the parent.

Currently we get away with taking the RPIT's generics and method
generics and flattening them both into a new generics list, preserving
the def-id of each of the parameters.
(This may cause issues with def-ids having the wrong parents, but in the worst case this will cause
diagnostics issues.
If this ends up being an issue, we can synthesize
new def-ids for generic params whose parent is the GAT.)

  An illustrated example 

```rust
trait Foo {
    fn method<'early: 'early, 'late, T>() -> impl Sized + Captures<'early, 'late>;
}
```

Would desugar to...

```rust
trait Foo {
    //       vvvvvvvvv method's generics
    //                  vvvvvvvvvvvvvvvvvvvvvvvv opaque's generics
    type Gat<'early, T, 'early_duplicated, 'late>: Sized + Captures<'early_duplicated, 'late>;

    fn method<'early: 'early, 'late, T>() -> Self::Gat<'early, T, 'early, 'late>;
}
```

## `generics_of` for the impl

The generics for an impl's GAT are a bit more interesting.
They are composed of RPITIT's own generics (from the trait definition), appended
onto the impl's methods generics.
This has the same issue as above,
where the generics for the GAT have parameters whose def-ids have the
wrong parent, but this should only cause issues in diagnostics.

We could fix this similarly if we were to synthesize new generics
def-ids, but this can be done later in a forwards-compatible way,
perhaps by a interested new contributor.

Source: [`return-position-impl-trait-in-trait`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/return-position-impl-trait-in-trait.md#generics_of-for-the-trait).
