# Lifetime (`L`) and binder (`G`)

## Lifetime

> lifetime → `L` *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)*

A *lifetime* is used to encode an anonymous (numbered) lifetime, either erased or [higher-ranked](#binder).
It starts with the character `L` and is followed by a *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)*.
Index 0 is always erased.
Indices starting from 1 refer (as de Bruijn indices) to a higher-ranked lifetime bound by one of the enclosing [binder](#binder)s.

> **Recommended Demangling**
>
> A *lifetime* may be displayed like a Rust lifetime using a single quote.
>
> Index 0 should be displayed as `'_`.
> Index 0 should not be displayed for lifetimes in a *[ref-type](type-arrays-tuples-references-pointers-and-functions.md)*, *[mut-ref-type](type-arrays-tuples-references-pointers-and-functions.md)*, or *[dyn-trait-type](type-trait-objects-pattern-types-and-named-types.md)*.
>
> A lifetime can be displayed by converting the De Bruijn index to a De Bruijn level
> (level = number of bound lifetimes - index) and selecting a unique name for each level.
> For example, starting with single lowercase letters such as `'a` for level 0.
> Levels over 25 may consider printing the numeric lifetime as in `'_123`.
> See *[binder](#binder)* for more on lifetime indexes and ordering.

> Example:
> ```rust
> fn main() {
>     example::<fn(&u8, &u16)>();
> }
>
> pub fn example<T>() {}
> ```
>
> The symbol for the function `example` is:
>
> ```text
> _RINvCs7qp2U7fqm6G_7mycrate7exampleFG0_RL1_hRL0_tEuEB2_
>                                    │└┬┘│└┬┘││└┬┘││
>                                    │ │ │ │ ││ │ │└── end of input types
>                                    │ │ │ │ ││ │ └─── type u16
>                                    │ │ │ │ ││ └───── lifetime #1 'b
>                                    │ │ │ │ │└─────── reference type
>                                    │ │ │ │ └──────── type u8
>                                    │ │ │ └────────── lifetime #2 'a
>                                    │ │ └──────────── reference type
>                                    │ └────────────── binder with 2 lifetimes
>                                    └──────────────── function type
> ```
>
> Recommended demangling: `mycrate::example::<for<'a, 'b> fn(&'a u8, &'b u16)>`

## Binder

> binder → `G` *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)*

A *binder* represents the number of [higher-ranked trait bound](../../language/type-system/trait-and-lifetime-bounds/higher-ranked-trait-bounds.md) lifetimes to bind.
It consists of the character `G` followed by a *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)*.
The value 1 should be added to the *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)* when decoding
(such that the *base-62-number* encoding of `_` is interpreted as having 1 binder).

A *lifetime* rule can then refer to these numbered lifetimes.
The lowest indices represent the innermost lifetimes.
The number of bound lifetimes is the value of *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)* plus one.

For example, in `for<'a, 'b> fn(for<'c> fn (...))`, any [lifetime](#lifetime)s in `...`
(but not inside more binders) will observe the indices 1, 2, and 3 to refer to `'c`, `'b`, and `'a`, respectively.

> **Recommended Demangling**
>
> A *binder* may be printed using `for<…>` syntax listing the lifetimes as recommended in *[lifetime](#lifetime)*.
> See *[lifetime](#lifetime)* for an example.

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#lifetime).
