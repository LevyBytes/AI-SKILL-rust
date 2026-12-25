# Path: Nested path (`N`) and its namespace letter

> nested-path → `N` *[namespace](#namespace)* *[path](path-productions.md)* *[identifier](identifier.md)*

A *nested-path* is a path representing an optionally named entity.
It consists of the character `N` followed by a *[namespace](#namespace)* indicating the namespace of the entity,
followed by a *[path](path-productions.md)* which is a path representing the parent of the entity,
followed by an *[identifier](identifier.md)* of the entity.

The identifier of the entity may have a length of 0 when the entity is not named.
For example, entities like closures, tuple-like struct constructors, and anonymous constants may not have a name.
The identifier may still have a disambiguator unless the disambiguator is 0.

> **Recommended Demangling**
>
> A *nested-path* can be displayed by first displaying the *[path](path-productions.md)* followed by a `::` separator followed by the *[identifier](identifier.md)*.
> If the *[identifier](identifier.md)* is empty, then the separating `::` should not be displayed.
>
> If a *[namespace](#namespace)* is specified, then extra context may be added such as: \
> *[path](path-productions.md)* `::{` *[namespace](#namespace)* (`:` *[identifier](identifier.md)*)<sub>opt</sub> `#` *disambiguator*<sub>as base-10 number</sub> `}`
>
> Here the namespace `C` may be printed as `closure` and `S` as `shim`.
> Others may be printed by their character tag.
> The `:` *name* portion may be skipped if the name is empty.
>
> The *[disambiguator](disambiguator.md)* in the *[identifier](identifier.md)* may be displayed if a *[namespace](#namespace)* is specified.
> In other situations, it is usually not necessary to display the *[disambiguator](disambiguator.md)*.
> If it is displayed, it is recommended to place it in brackets, for example `[284a76a8b41a7fd3]`.
> If the *[disambiguator](disambiguator.md)* is not present, then its value is 0 and it can always be omitted from display.

> Example:
> ```rust
> fn main() {
>     let x = || {};
>     let y = || {};
>     x();
>     y();
> }
> ```
>
> The symbol for the closure `x` in crate `mycrate` is:
>
> ```text
> _RNCNvCsgStHSCytQ6I_7mycrate4main0B3_
>   ││└─────────────┬─────────────┘│
>   ││              │              │
>   ││              │              └── identifier with length 0
>   ││              └───────────────── path to "mycrate::main"
>   │└──────────────────────────────── closure namespace
>   └───────────────────────────────── nested-path
> ```
>
> The symbol for the closure `y` is similar, with a disambiguator:
>
> ```text
> _RNCNvCsgStHSCytQ6I_7mycrate4mains_0B3_
>                                  ││
>                                  │└── base-62-number 0
>                                  └─── disambiguator 1 (base-62-number+1)
> ```
>
> Recommended demangling:
> * `x`: `mycrate::main::{closure#0}`
> * `y`: `mycrate::main::{closure#1}`

## Namespace

> namespace → *[lower](decimal-and-base-62-numbers.md#common-rules)* | *[upper](decimal-and-base-62-numbers.md#common-rules)*

A *namespace* is used to segregate names into separate logical groups, allowing identical names to otherwise avoid collisions.
It consists of a single character of an upper or lowercase ASCII letter.
Lowercase letters are reserved for implementation-internal disambiguation categories (and demanglers should never show them).
Uppercase letters are used for special namespaces which demanglers may display in a special way.

Uppercase namespaces are:

* `C` - A closure.
* `S` - A shim. Shims are added by the compiler in some situations where an intermediate is needed.
  For example, a `fn()` pointer to a function with the [`#[track_caller]` attribute](../../language/attributes/code-generation/the-track-caller-attribute.md#the-track_caller-attribute) needs a shim to deal with the implicit caller location.

> **Recommended Demangling**
>
> See *nested-path* for recommended demangling.

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#path-nested-path).
