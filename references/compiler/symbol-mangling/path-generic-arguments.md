# Path: Generic arguments (`I`)

> generic-args → `I` *[path](path-productions.md)* {*generic-arg*} `E`
>
> generic-arg → \
>       *[lifetime](lifetime-and-binder.md#lifetime)* \
>    | *[type](type-tags-for-basic-types.md)* \
>    | `K` *[const](const-generic-values.md)*

A *generic-args* is a path representing a list of generic arguments.
It consists of the character `I` followed by a *[path](path-productions.md)* to the defining entity, followed by zero or more generic-args terminated by the character `E`.

Each *generic-arg* is either a *[lifetime](lifetime-and-binder.md#lifetime)* (starting with the character `L`), a *[type](type-tags-for-basic-types.md)*, or the character `K` followed by a *[const](const-generic-values.md)* representing a const argument.

> **Recommended Demangling**
>
> A *generic-args* may be printed as: *[path](path-productions.md)* `::`<sub>opt</sub> `<` comma-separated list of args `>`
> The `::` separator may be elided for type paths (similar to Rust's rules).

> > Example:
> ```rust
> fn main() {
>     example([123]);
> }
>
> fn example<T, const N: usize>(x: [T; N]) {}
> ```
>
> The symbol for the function `example` is:
>
> ```text
> _RINvCsgStHSCytQ6I_7mycrate7examplelKj1_EB2_
>   │└──────────────┬───────────────┘││││││
>   │               │                │││││└── end of generic-args
>   │               │                ││││└─── end of const-data
>   │               │                │││└──── const value `1`
>   │               │                ││└───── const type `usize`
>   │               │                │└────── const generic
>   │               │                └─────── generic type i32
>   │               └──────────────────────── path to "mycrate::example"
>   └──────────────────────────────────────── generic-args
> ```
>
> Recommended demangling: `mycrate::example::<i32, 1>`

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#path-generic-arguments).
