# Path: Inherent impl (`M`)

> inherent-impl → `M` *[impl-path](path-impl.md)* *[type](type-tags-for-basic-types.md)*

An *inherent-impl* indicates a path to an [inherent implementation](../../language/items/implementations/inherent-implementations.md#inherent-implementations).
It consists of the character `M` followed by an *[impl-path](path-impl.md)*, which uniquely identifies the impl block the item is defined in.
Following that is a *[type](type-tags-for-basic-types.md)* representing the `Self` type of the impl.

> **Recommended Demangling**
>
> An *inherent-impl* can be displayed as a qualified path segment to the *[type](type-tags-for-basic-types.md)* within angled brackets.
> The *[impl-path](path-impl.md)* usually need not be displayed.

> Example:
> ```rust
> struct Example;
> impl Example {
>     fn foo() {}
> }
> ```
>
> The symbol for `foo` in the impl for `Example` is:
>
> ```text
> _RNvMs_Cs4Cv8Wi1oAIB_7mycrateNtB4_7Example3foo
>     │├┘└─────────┬──────────┘└────┬──────┘
>     ││           │                │
>     ││           │                └── Self type "Example"
>     ││           └─────────────────── path to the impl's parent "mycrate"
>     │└─────────────────────────────── disambiguator 1
>     └──────────────────────────────── inherent-impl
> ```
>
> Recommended demangling: `<mycrate::Example>::foo`

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#path-inherent-impl).
