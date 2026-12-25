# Derive for standard traits

The compiler is capable of providing basic implementations for some traits via
the `#[derive]` [attribute](../attributes/attributes.md). These traits can still be
manually implemented if a more complex behavior is required.

The following is a list of derivable traits:

* Comparison traits:
  [`Eq`](../../core/cmp/eq-trait-and-derive.md), [`PartialEq`](../../core/cmp/partial-eq-trait/partial-eq-trait.md), [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md), [`PartialOrd`](../../core/cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md).
* [`Clone`](../../core/clone/clone-trait/clone-trait-and-additional-implementors.md), to create `T` from `&T` via a copy.
* [`Copy`](../../core/marker/copy-trait/copy-trait.md), to give a type 'copy semantics' instead of 'move semantics'.
* [`Hash`](../../core/hash/hash-trait/hash-trait.md), to compute a hash from `&T`.
* [`Default`](../../core/default-trait/default-trait.md), to create an empty instance of a data type.
* [`Debug`](../../core/fmt/debug-trait/debug-trait.md), to format a value using the `{:?}` formatter.

The full example is in [derive-example.rs](../../../assets/by-example/derive-example.rs), 45 lines. It is marked `editable` upstream.

## See also:

[`derive`](../../language/attributes/attributes.md)

Source: [`derive`](https://doc.rust-lang.org/1.100.1/rust-by-example/trait/derive.html).
