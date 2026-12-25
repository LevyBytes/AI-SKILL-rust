# Path: Trait impl (`X`)

> trait-impl → `X` *[impl-path](path-impl.md)* *[type](type-tags-for-basic-types.md)* *[path](path-productions.md)*

A *trait-impl* indicates a path to a [trait implementation](../../language/items/implementations/trait-implementations-and-the-orphan-rule.md).
It consists of the character `X` followed by an *[impl-path](path-impl.md)* to the impl's parent followed by the *[type](type-tags-for-basic-types.md)* representing the `Self` type of the impl followed by a *[path](path-productions.md)* to the trait.

> **Recommended Demangling**
>
> A *trait-impl* can be displayed as a qualified path segment using the `<` *type* `as` *path* `>` syntax.
> The *[impl-path](path-impl.md)* usually need not be displayed.

> Example:
> ```rust
> struct Example;
> trait Trait {
>     fn foo();
> }
> impl Trait for Example {
>     fn foo() {}
> }
> ```
>
> The symbol for `foo` in the trait impl for `Example` is:
>
> ```text
> _RNvXCs15kBYyAo9fc_7mycrateNtB2_7ExampleNtB2_5Trait3foo
>     │└─────────┬──────────┘└─────┬─────┘└────┬────┘
>     │          │                 │           │
>     │          │                 │           └── path to the trait "Trait"
>     │          │                 └────────────── Self type "Example"
>     │          └──────────────────────────────── path to the impl's parent "mycrate"
>     └─────────────────────────────────────────── trait-impl
> ```
>
> Recommended demangling: `<mycrate::Example as mycrate::Trait>::foo`

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#path-trait-impl).
