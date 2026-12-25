# The macro definition hierarchy: `SyntaxContextData`

The second hierarchy tracks the order of macro definitions, i.e., when we are
expanding one macro another macro definition is revealed in its output.
This one is a bit tricky and more complex than the other two hierarchies.

[`SyntaxContext`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContext.html) represents a whole chain in this hierarchy via an ID.
[`SyntaxContextData`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContextData.html) contains data associated with the given
[`SyntaxContext`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContext.html); mostly it is a cache for results of filtering that chain in different ways.
 [`SyntaxContextData::parent`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContextData.html#structfield.parent) is the child-to-parent
link here, and [`SyntaxContextData::outer_expns`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContextData.html#structfield.outer_expn) are individual elements in the chain.
The "chaining-operator" is [`SyntaxContext::apply_mark`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContext.html#method.apply_mark) in compiler code.

A [`Span`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/struct.Span.html), mentioned above, is actually just a compact representation of
a code location and [`SyntaxContext`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContext.html).
Likewise, an [`Ident`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Ident.html) is just an interned
[`Symbol`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Symbol.html) + `Span` (i.e. an interned string + hygiene data).

For built-in macros, we use the context:
[`SyntaxContext::empty().apply_mark(expn_id)`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContext.html#method.apply_mark), and such macros are
considered to be defined at the hierarchy root.
We do the same for `proc macro`s because we haven't implemented cross-crate hygiene yet.

If the token had context `X` before being produced by a macro then after being
produced by the macro it has context `X -> macro_id`.
Here are some examples:

Example 0:

```rust,ignore
macro m() { ident }

m!();
```

Here `ident` which initially has context [`SyntaxContext::root`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContext.html#method.root) has
context `ROOT -> id(m)` after it's produced by `m`.

Example 1:

```rust,ignore
macro m() { macro n() { ident } }

m!();
n!();
```

In this example the `ident` has context `ROOT` initially, then `ROOT -> id(m)`
after the first expansion, then `ROOT -> id(m) -> id(n)`.

Example 2:

Note that these chains are not entirely determined by their last element, in
other words [`ExpnId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.ExpnId.html) is not isomorphic to [`SyntaxContext`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContext.html).

```rust,ignore
macro m($i: ident) { macro n() { ($i, bar) } }

m!(foo);
```

After all expansions, `foo` has context `ROOT -> id(n)` and `bar` has context
`ROOT -> id(m) -> id(n)`.

Currently this hierarchy for tracking macro definitions is subject to the
so-called ["context transplantation hack"](https://github.com/rust-lang/rust/pull/51762#issuecomment-401400732). Modern (i.e. experimental)
macros have stronger hygiene than the legacy "Macros By Example" (MBE)
system which can result in weird interactions between the two.
The hack is intended to make things "just work" for now.

Source: [`macro-expansion`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/macro-expansion.md#the-macro-definition-hierarchy).
