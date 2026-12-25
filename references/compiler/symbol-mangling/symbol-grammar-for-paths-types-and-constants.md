# Symbol grammar summary: Symbol grammar for paths, types and constants

The following is a summary of all of the productions of the symbol grammar.

> [symbol-name](symbol-name.md) → `_R` *[decimal-number](decimal-and-base-62-numbers.md#common-rules)*<sub>opt</sub> *[path](path-productions.md)* *[instantiating-crate](instantiating-crate.md#instantiating-crate)*<sub>opt</sub> *[vendor-specific-suffix](vendor-specific-suffix.md#vendor-specific-suffix)*<sub>opt</sub>
>
> [path](path-productions.md) → \
>       *[crate-root](path-crate-root.md)* \
>    | *[inherent-impl](path-inherent-impl.md)* \
>    | *[trait-impl](path-trait-impl.md)* \
>    | *[trait-definition](path-trait-definition.md)* \
>    | *[nested-path](path-nested-path-and-namespace.md)* \
>    | *[generic-args](path-generic-arguments.md)* \
>    | *[backref](backref.md)*
>
> [crate-root](path-crate-root.md) → `C` *[identifier](identifier.md)* \
> [inherent-impl](path-inherent-impl.md) → `M` *[impl-path](path-impl.md)* *[type](type-tags-for-basic-types.md)* \
> [trait-impl](path-trait-impl.md) → `X` *[impl-path](path-impl.md)* *[type](type-tags-for-basic-types.md)* *[path](path-productions.md)* \
> [trait-definition](path-trait-definition.md) → `Y` *[type](type-tags-for-basic-types.md)* *[path](path-productions.md)* \
> [nested-path](path-nested-path-and-namespace.md) → `N` *[namespace](path-nested-path-and-namespace.md#namespace)* *[path](path-productions.md)* *[identifier](identifier.md)* \
> [generic-args](path-generic-arguments.md) → `I` *[path](path-productions.md)* {*[generic-arg](path-generic-arguments.md)*} `E`
>
> [identifier](identifier.md) → *[disambiguator](disambiguator.md)*<sub>opt</sub> *[undisambiguated-identifier](identifier.md)* \
> [undisambiguated-identifier](identifier.md) → `u`<sub>opt</sub> *[decimal-number](decimal-and-base-62-numbers.md#common-rules)* `_`<sub>opt</sub> *[bytes](identifier.md)* \
> [bytes](identifier.md) → {*UTF-8 bytes*}
>
> [disambiguator](disambiguator.md) → `s` *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)*
>
> [impl-path](path-impl.md) → *[disambiguator](disambiguator.md)*<sub>opt</sub> *[path](path-productions.md)*
>
> [type](type-tags-for-basic-types.md) → \
>       *[basic-type](type-tags-for-basic-types.md)* \
>    | *[array-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[slice-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[tuple-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[ref-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[mut-ref-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[const-ptr-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[mut-ptr-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[fn-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[dyn-trait-type](type-trait-objects-pattern-types-and-named-types.md)* \
>    | *[pattern-type](type-trait-objects-pattern-types-and-named-types.md)* \
>    | *[path](path-productions.md)* \
>    | *[backref](backref.md)*
>
> [basic-type](type-tags-for-basic-types.md) → *[lower](decimal-and-base-62-numbers.md#common-rules)* \
> [array-type](type-arrays-tuples-references-pointers-and-functions.md) → `A` *[type](type-tags-for-basic-types.md)* *[const](const-generic-values.md)* \
> [slice-type](type-arrays-tuples-references-pointers-and-functions.md) → `S` *[type](type-tags-for-basic-types.md)* \
> [tuple-type](type-arrays-tuples-references-pointers-and-functions.md) → `T` {*[type](type-tags-for-basic-types.md)*} `E` \
> [ref-type](type-arrays-tuples-references-pointers-and-functions.md) →  `R` *[lifetime](lifetime-and-binder.md#lifetime)*<sub>opt</sub> *[type](type-tags-for-basic-types.md)* \
> [mut-ref-type](type-arrays-tuples-references-pointers-and-functions.md) → `Q` *[lifetime](lifetime-and-binder.md#lifetime)*<sub>opt</sub> *[type](type-tags-for-basic-types.md)* \
> [const-ptr-type](type-arrays-tuples-references-pointers-and-functions.md) → `P` *[type](type-tags-for-basic-types.md)* \
> [mut-ptr-type](type-arrays-tuples-references-pointers-and-functions.md) → `O` *[type](type-tags-for-basic-types.md)* \
> [fn-type](type-arrays-tuples-references-pointers-and-functions.md) → `F` *[fn-sig](type-arrays-tuples-references-pointers-and-functions.md)* \
> [dyn-trait-type](type-trait-objects-pattern-types-and-named-types.md) → `D` *[dyn-bounds](type-trait-objects-pattern-types-and-named-types.md)* *[lifetime](lifetime-and-binder.md#lifetime)*
> [pattern-type](type-trait-objects-pattern-types-and-named-types.md) → `W` *[pattern-kind]*
>
> [pattern-kind] → \
>       *[range-pattern-kind]* \
>    *[or-pattern-kind]*
>
> [range-pattern-kind] -> `R` *[const](const-generic-values.md)* *[const](const-generic-values.md)* \
> [or-pattern-kind] -> `O` *[pattern-kind]* `E` \
>
> [namespace](path-nested-path-and-namespace.md#namespace) → *[lower](decimal-and-base-62-numbers.md#common-rules)* | *[upper](decimal-and-base-62-numbers.md#common-rules)*
>
> [generic-arg](path-generic-arguments.md) → \
>       *[lifetime](lifetime-and-binder.md#lifetime)* \
>    | *[type](type-tags-for-basic-types.md)* \
>    | `K` *[const](const-generic-values.md)*
>
> [lifetime](lifetime-and-binder.md#lifetime) → `L` *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)*
>
> [const](const-generic-values.md) → \
>       *[type](type-tags-for-basic-types.md)* *[const-data](const-generic-values.md)* \
>    | `p` \
>    | *[backref](backref.md)*
>
> [const-data](const-generic-values.md) → `n`<sub>opt</sub> {*[hex-digit](const-generic-values.md)*} `_`
>
> [hex-digit](const-generic-values.md) → *[digit](decimal-and-base-62-numbers.md#common-rules)* | `a` | `b` | `c` | `d` | `e` | `f`
>
> [fn-sig](type-arrays-tuples-references-pointers-and-functions.md) → *[binder](lifetime-and-binder.md#binder)*<sub>opt</sub> `U`<sub>opt</sub> (`K` *[abi](type-arrays-tuples-references-pointers-and-functions.md)*)<sub>opt</sub> {*[type](type-tags-for-basic-types.md)*} `E` *[type](type-tags-for-basic-types.md)*
>
> [abi](type-arrays-tuples-references-pointers-and-functions.md) → \
>       `C` \
>    | *[undisambiguated-identifier](identifier.md)*
>
> [dyn-bounds](type-trait-objects-pattern-types-and-named-types.md) → *[binder](lifetime-and-binder.md#binder)*<sub>opt</sub> {*[dyn-trait](type-trait-objects-pattern-types-and-named-types.md)*} `E` \
> [dyn-trait](type-trait-objects-pattern-types-and-named-types.md) → *[path](path-productions.md)* {*[dyn-trait-assoc-binding](type-trait-objects-pattern-types-and-named-types.md)*} \
> [dyn-trait-assoc-binding](type-trait-objects-pattern-types-and-named-types.md) → `p` *[undisambiguated-identifier](identifier.md)* *[type](type-tags-for-basic-types.md)*
>
> [binder](lifetime-and-binder.md#binder) → `G` *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)*
>
> [backref](backref.md) → `B` *[base-62-number](decimal-and-base-62-numbers.md#base-62-number)*
>
> [instantiating-crate](instantiating-crate.md#instantiating-crate) → *[path](path-productions.md)*

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#symbol-grammar-summary).
