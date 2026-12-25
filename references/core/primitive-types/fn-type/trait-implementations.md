# Primitive type `fn`: trait implementations and comparing function pointers

## Trait implementations

In this documentation the shorthand `fn(T₁, T₂, …, Tₙ)` is used to represent non-variadic
function pointers of varying length. Note that this is a convenience notation to avoid
repetitive documentation, not valid Rust syntax.

The following traits are implemented for function pointers with any number of arguments and
any ABI.

* [`PartialEq`](../../cmp/partial-eq-trait/partial-eq-trait.md)
* [`Eq`](../../cmp/eq-trait-and-derive.md)
* [`PartialOrd`](../../cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md)
* [`Ord`](../../cmp/ord-trait/ord-trait-and-corollaries.md)
* [`Hash`](../../hash/hash-trait/hash-trait.md)
* [`Pointer`](../../fmt/pointer-trait.md)
* [`Debug`](../../fmt/debug-trait/debug-trait.md)
* [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md)
* [`Copy`](../../marker/copy-trait/copy-trait.md)
* [`Send`](../../marker/send-trait.md)
* [`Sync`](../../marker/sync-trait.md)
* [`Unpin`](../../marker/unpin-trait.md)
* [`UnwindSafe`](../../panic/unwind-safe-and-ref-unwind-safe.md)
* [`RefUnwindSafe`](../../panic/unwind-safe-and-ref-unwind-safe.md)

Note that while this type implements `PartialEq`, comparing function pointers is unreliable:
pointers to the same function can compare inequal (because functions are duplicated in multiple
codegen units), and pointers to *different* functions can compare equal (since identical
functions can be deduplicated within a codegen unit).

In addition, all *safe* function pointers implement [`Fn`](../../ops/closure-traits/fn-trait.md), [`FnMut`](../../ops/closure-traits/fn-mut-trait.md), and [`FnOnce`](../../ops/closure-traits/fn-once-trait.md), because
these traits are specially known to the compiler.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1921).
