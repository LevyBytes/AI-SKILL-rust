# Type: pattern types, trait objects and named types

* `W` - A pattern-type `u32 is 0..100`.
  > pattern-type → `W` *[pattern-kind]*
  >
  > pattern-kind → \
  >       *[range-pattern-kind]* \
  >    *[or-pattern-kind]*
  >
  > range-pattern-kind → `R` *[const](const-generic-values.md)* *[const](const-generic-values.md)*
  >
  > or-pattern-kind → `O` *[pattern-kind]* `E`

  While or patterns can be nested in theory, in practice this does not happen and they are instead flattened.

  Range patterns have a start and end constant that are both included in the range.
  The end must be larger than the start (there can be no wraparound). To emulate wraparound,
  you need to use an or pattern of the two ranges to the upper limit and from the lower limit.

* `D` - A [trait object](../../language/type-system/types/trait-objects.md) `dyn Trait<Assoc=X> + Send + 'a`.

  > dyn-trait-type → `D` *dyn-bounds* *[lifetime](lifetime-and-binder.md#lifetime)*
  >
  > dyn-bounds → *[binder](lifetime-and-binder.md#binder)*<sub>opt</sub> {*dyn-trait*} `E`
  >
  > dyn-trait → *[path](path-productions.md)* {*dyn-trait-assoc-binding*}
  >
  > dyn-trait-assoc-binding → `p` *[undisambiguated-identifier](identifier.md)* *type-or-const*
  >
  > type-or-const → \
  >       *[type](type-tags-for-basic-types.md)* \
  >    | `K` *[const](const-generic-values.md)*

  The tag `D` is followed by a *dyn-bounds* which encodes the trait bounds,
  followed by a *[lifetime](lifetime-and-binder.md#lifetime)* of the trait object lifetime bound.

  A *dyn-bounds* starts with an optional *[binder](lifetime-and-binder.md#binder)* which represents the higher-ranked trait bounds (`for<…>`).
  Following that is a sequence of *dyn-trait* terminated by the character `E`.

  Each *dyn-trait* represents a trait bound, which consists of a *[path](path-productions.md)* to the trait followed by zero or more *dyn-trait-assoc-binding* which list the associated types.

  Each *dyn-trait-assoc-binding* consists of a character `p` followed a *[undisambiguated-identifier](identifier.md)* representing the associated binding name, and finally a *type-or-const*.


* A *[path](path-productions.md)* to a named type.

* A *[backref](backref.md)* to refer to a previously encoded type.

> **Recommended Demangling**
>
> A *[type](type-tags-for-basic-types.md)* may be displayed as the type it represents, using typical Rust syntax to represent the type.

> Example:
> ```rust
> fn main() {
>     example::<[u16; 8]>();
> }
>
> pub fn example<T>() {}
> ```
>
> The symbol for function `example` is:
>
> ```text
> _RINvCs7qp2U7fqm6G_7mycrate7exampleAtj8_EB2_
>                                    │││├┘│
>                                    ││││ └─── end of generic args
>                                    │││└───── const data 8
>                                    ││└────── const type usize
>                                    │└─────── array element type u16
>                                    └──────── array type
> ```
>
> Recommended demangling: `mycrate::example::<[u16; 8]>`

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#type).
