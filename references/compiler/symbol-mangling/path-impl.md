# Path: Impl, the location of an `impl` block

> impl-path → *[disambiguator](disambiguator.md)*<sub>opt</sub> *[path](path-productions.md)*

An *impl-path* is a path used for *[inherent-impl](path-inherent-impl.md)* and *[trait-impl](path-trait-impl.md)* to indicate the path to parent of an [implementation](../../language/items/implementations/implementations.md).
It consists of an optional *[disambiguator](disambiguator.md)* followed by a *[path](path-productions.md)*.
The *[path](path-productions.md)* is the path to the parent that contains the impl.
The *[disambiguator](disambiguator.md)* can be used to distinguish between multiple impls within the same parent.

> **Recommended Demangling**
>
> An *impl-path* usually need not be displayed (unless the location of the impl is desired).

> Example:
> ```rust
> struct Example;
> impl Example {
>     fn foo() {}
> }
> impl Example {
>     fn bar() {}
> }
> ```
>
> The symbol for `foo` in the impl for `Example` is:
>
> ```text
> _RNvMCs7qp2U7fqm6G_7mycrateNtB2_7Example3foo
>      └─────────┬──────────┘
>                │
>                └── path to the impl's parent crate-root "mycrate"
> ```
>
> The symbol for `bar` is similar, though it has a disambiguator to indicate it is in a different impl block.
>
> ```text
> _RNvMs_Cs7qp2U7fqm6G_7mycrateNtB4_7Example3bar
>      ├┘└─────────┬──────────┘
>      │           │
>      │           └── path to the impl's parent crate-root "mycrate"
>      └────────────── disambiguator 1
> ```
>
> Recommended demangling:
> * `foo`: `<mycrate::Example>::foo`
> * `bar`: `<mycrate::Example>::bar`

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#path-impl).
