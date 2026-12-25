# Skipped well-formedness checks: binders and free type aliases

## Binders / higher-ranked types

Binders / Higher-Ranked Types reduce the amount well-formedness checking we do on a term, leaving well-formedness checking to when the bound is instantiated:

```rust,ignore
let _: for<'a> fn(Vec<[&'a ()]>);
---
// This doesn't end up being generated, because it happens within a HRB
[&'a ()]: Sized // slices aren't sized, this would fail!
```

Specifically, obligations involving variables from binders (`for<'a>`) are only checked when the binder is instantiated.
Some things are stilled checked under the `for<'a>`, but we still skip a lot of things.

A lot of unsoundness surrounds this behavior.
See: [#25860](https://github.com/rust-lang/rust/issues/25860), [#84591](https://github.com/rust-lang/rust/issues/84591).

Let's consider the following:

```rust,ignore
for<'a, 'b> fn(&'a &'b ())
```

The above HRB implies `'b: 'a` (a lifetime bound), rather than two completely separate lifetimes.
This is normal lifetime behavior, but during well-formedness checking we cannot prove that this bound is generally true[^horrible], so we skip it.

## Free type aliases

The right-hand side of Free Type Aliases[^fta] is not fully checked to be well-formed at the definition site, only the types of const generic arguments in the RHS are checked.

The following free type alias passes type checking, at time of writing:

```rust,ignore
type WorksButShouldNot = Vec<str>;
---
// This should fail! But we skip the RHS of free type aliases
str: Sized // Not generated
```

This shouldn't work, as both `T: Sized`, `str: Sized` are implied by `Vec<T>`.
This "passes" item-wfck because the RHS of a free type alias doesn't go through well-formedness checking _until it's used_.
Item-wfck is **deferred until use** for this specific case.

For Const Generics we still do a small amount of well-formedness checking at the definition site of a free type alias.
This is consistent with our current special-casing of const generic well-formedness checking when we skip over things like where bounds.

This means that the following, despite being of a similar form to the above example, fails as it should:

```rust,ignore
pub struct Consty<const A: bool>;
type Alias = Consty<42>;
---
// This *is* generated as an obligation, so this (correctly) fails.
42: bool // This is generated!
```

[^horrible]: Instead, this bound is checked during "MIR borrowck" when the lifetimes are instantiated.
[^fta]: Type aliases not associated with anything, i.e. a module-level `type Alias = Vec<u8>;`.

Source: [`well-formed`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/analysis/well-formed.md#binders--higher-ranked-types).
