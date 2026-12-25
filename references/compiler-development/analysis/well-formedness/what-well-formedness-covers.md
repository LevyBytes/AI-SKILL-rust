# What well-formedness (WF) is and is not in rustc

## What is well-formedness?

"Well-formed" means "correctly built"[^wf-history].
Something is _well-formed_ when its structure follows rules.
When we use this term in the Rust compiler we are concerned with establishing some kind of _internal consistency_.

## Well-formedness in Rust

To check that something is well-formed is to perform a "Well-formedness check".

In the Rust compiler there are two different forms of well-formedness checking:

- **Type-Level Term**[^terms][^terms-abbreviated] well-formedness check.
    - Also called "Term well-formedness" or "Term well-formedness checking".
    - Not a distinct analysis stage, this gets performed throughout analysis.
- **Item**[^items] well-formedness check (item-wfck.)
    - "Item-wfck" will often wind up requiring Terms be well-formed, but skips some areas.
    - Inner "Terms" can (incorrectly) get normalized first.
    - More coherent as a stage in the compiler than "term well-formedness" (which is performed in many places.)

See: [What Well-Formedness Isn't](#what-well-formedness-isnt).

## "well-formed" or "wellformed"?

Prefer "well-formed" over "wellformed", as this is consistent with logic literature.
This also gets abbreviated to WF in other parts of the dev guide / docs.

## Informal usage

In conversation, contributors may refer to something as "well-formed" and not necessarily mean what we cover here because "well-formedness" is a general phrase associated with the correctness of formal structures.
This isn't necessarily in error, but it should be looked out for.

## What well-formedness isn't

Well-formedness checking is not "number of parameters" or "parameter type" checking[^kind-checking].
Neither term well-formedness checking nor item-wfck is concerned with if a type with 2 parameters has 1 or 3 types applied to it (assuming no defaults), or if a const generic parameter has a type applied to it.
These kinds of problems will get handled during HIR-ty Lowering[^hir-ty-lower], not wfck.

Well-formedness doesn't check or validate lifetimes, this is handled in [MIR](../the-borrow-checker/mir-borrow-check.md).

Well-formedness in the Rust compiler doesn't correspond to "correct syntax" as it does in logic.
The term has a history of general use in a mathematical context of "follows a given set of rules".
In Rust, our original usage was closer to "this thing is internally consistent" with respect to the bounds on a type in places such as the original [clarification on projections and well-formedness RFC](https://github.com/rust-lang/rfcs/blob/master/text/1214-projections-lifetimes-and-wf.md).

[^wf-history]: In linguistics this is "grammatically correct", in logic it is "syntactically correct", and in casual mathematician use it can be read as a more general "follows the rules we set for this domain".
[^terms]: AKA Type expressions and subexpressions in the general sense, not a specific struct or enum in the rust compiler. See the [glossary](../../mir-to-binaries/glossary-and-reading/glossary-types-and-traits.md).
[^terms-abbreviated]: Abbreviated as "Terms" on this page in some areas.
[^items]: "Definition" style things in rust, See the [glossary](../../mir-to-binaries/glossary-and-reading/glossary-types-and-traits.md).
[^kind-checking]: AKA "kind checking", as we might see in languages like Haskell.
[^hir-ty-lower]: <https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_analysis/hir_ty_lowering/index.html>

Source: [`well-formed`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/analysis/well-formed.md).
