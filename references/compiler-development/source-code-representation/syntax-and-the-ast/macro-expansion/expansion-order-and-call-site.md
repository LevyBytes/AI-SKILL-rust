# The expansion order and call-site hierarchies, and backtraces

## The Expansion Order Hierarchy

The first hierarchy tracks the order of expansions, i.e., when a macro
invocation is in the output of another macro.

Here, the children in the hierarchy will be the "innermost" tokens.
The [`ExpnData`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.ExpnData.html) struct itself contains a subset of properties from both macro
definition and macro call available through global data.
[`ExpnData::parent`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.ExpnData.html#structfield.parent) tracks the child-to-parent link in this hierarchy.

For example:

```rust,ignore
macro_rules! foo { () => { println!(); } }

fn main() { foo!(); }
```

In this code, the AST nodes that are finally generated would have hierarchy
`root -> id(foo) -> id(println)`.

## The Call-site Hierarchy

The third and final hierarchy tracks the location of macro invocations.

In this hierarchy [`ExpnData::call_site`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.ExpnData.html#structfield.call_site) is the `child -> parent` link.

Here is an example:

```rust,ignore
macro bar($i: ident) { $i }
macro foo($i: ident) { $i }

foo!(bar!(baz));
```

For the `baz` AST node in the final output, the expansion-order hierarchy is
`ROOT -> id(foo) -> id(bar) -> baz`, while the call-site hierarchy is `ROOT -> baz`.

## Macro Backtraces

Macro backtraces are implemented in [`rustc_span`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/index.html) using the hygiene machinery
in [`rustc_span::hygiene`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/index.html).

Source: [`macro-expansion`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/macro-expansion.md#the-expansion-order-hierarchy).
