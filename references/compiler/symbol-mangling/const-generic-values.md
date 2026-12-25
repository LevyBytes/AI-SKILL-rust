# Const: mangled constant values

> const → \
>       *[type](type-tags-for-basic-types.md)* *const-data* \
>    | `p` \
>    | *[backref](backref.md)*
>
> const-data → `n`<sub>opt</sub> {*hex-digit*} `_`
>
> hex-digit → *[digit](decimal-and-base-62-numbers.md#common-rules)* | `a` | `b` | `c` | `d` | `e` | `f`

A *const* is used to encode a const value used in generics and types.
It has the following forms:

* A constant value encoded as a *[type](type-tags-for-basic-types.md)* which represents the type of the constant and *const-data* which is the constant value, followed by `_` to terminate the *const*.
* The character `p` which represents a [placeholder](#placeholders).
* A *[backref](backref.md)* to a previously encoded *const* of the same value.

The encoding of the *const-data* depends on the type:

* `bool` - The value `false` is encoded as `0_`, the value true is encoded as `1_`.
* `char` - The Unicode scalar value of the character is encoded in hexadecimal.
* Unsigned integers - The value is encoded in hexadecimal.
* Signed integers - The character `n` is a prefix to indicate that it is negative,
  followed by the absolute value encoded in hexadecimal.

> **Recommended Demangling**
>
> A *const* may be displayed by the const value depending on the type.
>
> The `p` placeholder should be displayed as the `_` character.
>
> For specific types:
> * `b` (bool) - Display as `true` or `false`.
> * `c` (char) - Display the character in as a Rust character (such as `'A'` or `'\n'`).
> * integers - Display the integer (either in decimal or hex).

> Example:
> ```rust
> fn main() {
>     example::<0x12345678>();
> }
>
> pub fn example<const N: u64>() {}
> ```
>
> The symbol for function `example` is:
>
> ```text
> _RINvCs7qp2U7fqm6G_7mycrate7exampleKy12345678_EB2_
>                                    ││└───┬───┘
>                                    ││    │
>                                    ││    └── const-data 0x12345678
>                                    │└─────── const type u64
>                                    └──────── const generic arg
> ```
>
> Recommended demangling: `mycrate::example::<305419896>`

## Placeholders

A *placeholder* may occur in circumstances where a type or const value is not relevant.

> Example:
> ```rust
> pub struct Example<T, const N: usize>([T; N]);
>
> impl<T, const N: usize> Example<T, N> {
>     pub fn foo() -> &'static () {
>         static EXAMPLE_STATIC: () = ();
>         &EXAMPLE_STATIC
>     }
> }
> ```
>
> In this example, the static `EXAMPLE_STATIC` would not be monomorphized by the type or const parameters `T` and `N`.
> Those will use the placeholder for those generic arguments.
> Its symbol is:
>
> ```text
> _RNvNvMCsd9PVOYlP1UU_7mycrateINtB4_7ExamplepKpE3foo14EXAMPLE_STATIC
>                              │             │││
>                              │             ││└── const placeholder
>                              │             │└─── const generic argument
>                              │             └──── type placeholder
>                              └────────────────── generic-args
> ```
>
> Recommended demangling: `<mycrate::Example<_, _>>::foo::EXAMPLE_STATIC`

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#const).
