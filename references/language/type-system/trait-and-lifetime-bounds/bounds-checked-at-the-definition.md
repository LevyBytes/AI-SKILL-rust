# Bounds checked at the definition

r[bound.trivial]
Bounds that don't use the item's parameters or [higher-ranked lifetimes](higher-ranked-trait-bounds.md) are checked when the item is defined. It is an error for such a bound to be false.

r[bound.special]
[`Copy`](../../../core/marker/copy-trait/copy-trait.md), [`Clone`](../../../core/clone/clone-trait/clone-trait-and-additional-implementors.md), and [`Sized`](../../../core/marker/sized-meta-sized-and-pointee-sized-traits.md) bounds are also checked for certain generic types when using the item, even if the use does not provide a concrete type. It is an error to have `Copy` or `Clone` as a bound on a mutable reference, [trait object](../types/trait-objects.md), or [slice](../types/slice-types.md). It is an error to have `Sized` as a bound on a trait object or slice.

```rust,compile_fail
struct A<'a, T>
where
    i32: Default,           // Allowed, but not useful
    i32: Iterator,          // Error: `i32` is not an iterator
    &'a mut T: Copy,        // (at use) Error: the trait bound is not satisfied
    [T]: Sized,             // (at use) Error: size cannot be known at compilation
{
    f: &'a T,
}
struct UsesA<'a, T>(A<'a, T>);
```

r[bound.trait-object]
Trait and lifetime bounds are also used to name [trait objects](../types/trait-objects.md).

Source: [`trait-bounds`](https://doc.rust-lang.org/1.100.1/reference/trait-bounds.html).
