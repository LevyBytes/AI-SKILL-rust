# `macro_metavar_expr_concat` language feature: Overview and syntax

## `macro_metavar_expr_concat`

The tracking issue for this feature is: [#124225](https://github.com/rust-lang/rust/issues/124225)

In stable Rust, there is no way to create new identifiers by joining identifiers to literals or other identifiers without using procedural macros such as [`paste`](https://crates.io/crates/paste).
 `#![feature(macro_metavar_expr_concat)]` introduces a way to do this, using the concat metavariable expression.

> This feature uses the syntax from [`macro_metavar_expr`](macro-metavar-expr-feature.md) but is otherwise
> independent. It replaces the since-removed unstable feature
> [`concat_idents`](https://github.com/rust-lang/rust/issues/29599).

> This is an experimental feature; it and its syntax will require a RFC before stabilization.

## Overview

`#![feature(macro_metavar_expr_concat)]` provides the `concat` metavariable expression for creating new identifiers:

```rust
#![feature(macro_metavar_expr_concat)]

macro_rules! create_some_structs {
    ($name:ident) => {
        pub struct ${ concat(First, $name) };
        pub struct ${ concat(Second, $name) };
        pub struct ${ concat(Third, $name) };
    }
}

create_some_structs!(Thing);
```

This macro invocation expands to:

```rust
pub struct FirstThing;
pub struct SecondThing;
pub struct ThirdThing;
```

## Syntax

This feature builds upon the metavariable expression syntax `${ .. }` as specified in [RFC 3086](https://rust-lang.github.io/rfcs/3086-macro-metavar-expr.html) ([`macro_metavar_expr`](macro-metavar-expr-feature.md)).
 `concat` is available like `${ concat(items) }`, where `items` is a comma separated sequence of idents and/or literals.

Source: [`macro-metavar-expr-concat`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/macro-metavar-expr-concat.html).
