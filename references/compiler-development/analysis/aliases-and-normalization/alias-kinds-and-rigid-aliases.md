# Aliases: kinds, and rigid, ambiguous and unnormalized aliases

## Aliases and normalization: Aliases

In Rust, there are a number of types that are considered equal to some "underlying" type.
Examples are inherent associated types, trait associated types, free type aliases (`type Foo = u32`), and opaque types (`-> impl RPIT`).
We consider such types to be "aliases".
Alias types are represented by the [`TyKind::Alias`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_type_ir/enum.TyKind.html#variant.Alias) variant, with the kind of alias tracked by the [`AliasTyKind`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_type_ir/enum.AliasTyKind.html) enum.

Normalization is the process of taking these alias types and replacing them with the underlying type that they are equal to.
For example, given some type alias `type Foo = u32`, normalizing `Foo` would give `u32`.

In addition to *types*, the concept of an alias also applies to constants/const generics.
However, right now in the compiler, we don't really treat const aliases as a "first class concept",
so this chapter mostly discusses things in the context of types (even though the concepts transfer just fine).

## Rigid, ambiguous and unnormalized aliases

Aliases can either be "rigid", "ambiguous", or simply unnormalized.

We consider types to be rigid if their "shape" isn't going to change.
For example, `Box` is rigid as no amount of normalization can turn a `Box` into a `u32`,
whereas `<vec::IntoIter<u32> as Iterator>::Item` is not rigid as it can be normalized to `u32`.

Aliases are rigid when we will never be able to normalize them further.
A concrete example of a *rigid* alias would be `<T as Iterator>::Item` in an environment where there is no `T: Iterator<Item = ...>` bound,
only a `T: Iterator` bound:

```rust
fn foo<T: Iterator>() {
    // This alias is *rigid*
    let _: <T as Iterator>::Item;
}

fn bar<T: Iterator<Item = u32>>() {
    // This alias is *not* rigid as it can be normalized to `u32`
    let _: <T as Iterator>::Item;
}
```

When an alias can't yet be normalized but may wind up normalizable in the [current environment](../typing-param-envs/typing-env-and-typing-mode.md),
we consider it to be an "ambiguous" alias.
This can occur when an alias contains inference variables,
which prevent being able to determine how the trait is implemented:

```rust
fn foo<T: Iterator, U: Iterator>() {
    // This alias is considered to be "ambiguous"
    let _: <_ as Iterator>::Item;
}
```

The reason we call them "ambiguous" aliases is because its *ambiguous* whether this is a rigid alias or not.

The source of the `_: Iterator` trait impl is *ambiguous* (i.e. unknown).
It could be some `impl Iterator for u32` or it could be some `T: Iterator` trait bound; we don't know yet.
Depending on why `_: Iterator` holds,
the alias could be an unnormalized alias, or it could be a rigid alias; it's *ambiguous* what kind of alias this is.

Finally, an alias can just be unnormalized.
`<Vec<u32> as IntoIterator>::Iter` is an unnormalized alias as it can already be normalized to `std::vec::IntoIter<u32>`,
only it just hasn't been done yet.

It is worth noting that Free and Inherent aliases cannot be rigid or ambiguous as naming them also implies having resolved the definition of the alias, which specifies the underlying type of the alias.

## Opaque types

Opaque types are a relatively special kind of alias, and are covered in [their own chapter](../opaque-types/type-alias-impl-trait.md).

Source: [`normalization`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/normalization.md).
