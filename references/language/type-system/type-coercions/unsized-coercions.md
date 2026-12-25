# Unsized coercions

r[coerce.unsize]

r[coerce.unsize.intro]
The following coercions are called `unsized coercions`, since they relate to converting types to unsized types, and are permitted in a few cases where other coercions are not, as described above. They can still happen anywhere else a coercion can occur.

r[coerce.unsize.trait]
Two traits, [`Unsize`](../../../core/marker/unsize-trait.md) and [`CoerceUnsized`](../../../core/ops/coerce-unsized-trait.md), are used to assist in this process and expose it for library use. The following coercions are built-ins and, if `T` can be coerced to `U` with one of them, then an implementation of `Unsize<U>` for `T` will be provided:

r[coerce.unsize.slice]

* `[T; n]` to `[T]`.

r[coerce.unsize.trait-object]

* `T` to `dyn U`, when `T` implements `U + Sized`, and `U` is [dyn compatible](../../items/traits/which-traits-are-dyn-compatible.md).

r[coerce.unsize.trait-upcast]

* `dyn T` to `dyn U`, when `U` is one of `T`'s [supertraits](../../items/traits/supertraits.md#supertraits).
    * This allows dropping auto traits, i.e. `dyn T + Auto` to `dyn U` is allowed.
    * This allows adding auto traits if the principal trait has the auto trait as a super trait, i.e. given `trait T: U + Send {}`, `dyn T` to `dyn T + Send` or to `dyn U + Send` coercions are allowed.

r[coerce.unsized.composite]

* `Foo<..., T, ...>` to `Foo<..., U, ...>`, when:
    * `Foo` is a struct.
    * `T` implements `Unsize<U>`.
    * The last field of `Foo` has a type involving `T`.
    * If that field has type `Bar<T>`, then `Bar<T>` implements `Unsize<Bar<U>>`.
    * T is not part of the type of any other fields.

r[coerce.unsized.pointer]
Additionally, a type `Foo<T>` can implement `CoerceUnsized<Foo<U>>` when `T` implements `Unsize<U>` or `CoerceUnsized<Foo<U>>`. This allows it to provide an unsized coercion to `Foo<U>`.

> [!NOTE]
> While the definition of the unsized coercions and their implementation has been stabilized, the traits themselves are not yet stable and therefore can't be used directly in stable Rust.

Source: [`type-coercions`](https://doc.rust-lang.org/1.100.1/reference/type-coercions.html#unsized-coercions).
