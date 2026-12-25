# Dyn compatibility: the rules a trait must meet

r[items.traits.dyn-compatible]

r[items.traits.dyn-compatible.intro]
A dyn-compatible trait can be the base trait of a [trait object](../../type-system/types/trait-objects.md). A trait is *dyn compatible* if it has the following qualities:

r[items.traits.dyn-compatible.supertraits]

* All [supertraits](supertraits.md#supertraits) must also be dyn compatible.

r[items.traits.dyn-compatible.sized]

* `Sized` must not be a [supertrait](supertraits.md#supertraits). In other words, it must not require `Self: Sized`.

r[items.traits.dyn-compatible.associated-consts]

* It must not have any associated constants.

r[items.traits.dyn-compatible.associated-types]

* It must not have any associated types with generics.

r[items.traits.dyn-compatible.associated-functions]

* All associated functions must either be dispatchable from a trait object or be explicitly non-dispatchable:
    * Dispatchable functions must:
        * Not have any type parameters (although lifetime parameters are allowed).
        * Be a [method](../associated-items/methods-and-the-type-of-self.md) that does not use `Self` except in the type of the receiver.
        * Have a receiver with one of the following types:
            * `&Self` (i.e. `&self`)
            * `&mut Self` (i.e `&mut self`)
            * [`Box<Self>`](../../special-types-and-traits/smart-pointers-cells-and-markers.md#boxt)
            * [`Rc<Self>`](../../special-types-and-traits/smart-pointers-cells-and-markers.md#rct)
            * [`Arc<Self>`](../../special-types-and-traits/smart-pointers-cells-and-markers.md#arct)
            * [`Pin<P>`](../../special-types-and-traits/smart-pointers-cells-and-markers.md#pinp) where `P` is one of the types above
        * Not have an opaque return type; that is,
            * Not be an `async fn` (which has a hidden `Future` type).
            * Not have a return position `impl Trait` type (`fn example(&self) -> impl Trait`).
        * Not have a `where Self: Sized` bound (receiver type of `Self` (i.e. `self`) implies this).
        * Not have a C-variadic parameter (`_: ...`).
    * Explicitly non-dispatchable functions require:
        * Have a `where Self: Sized` bound (receiver type of `Self` (i.e. `self`) implies this).

r[items.traits.dyn-compatible.async-traits]

* The [`AsyncFn`](../../../core/ops/closure-traits/async-fn-trait.md), [`AsyncFnMut`](../../../core/ops/closure-traits/async-fnmut-trait.md), and [`AsyncFnOnce`](../../../core/ops/closure-traits/async-fnonce-trait.md) traits are not dyn-compatible.

Source: [`traits`](https://doc.rust-lang.org/1.100.1/reference/items/traits.html#dyn-compatibility).
