# Expansion and AST integration, with name resolution and error recovery

## Expansion and AST Integration

Firstly, expansion happens at the crate level.
Given a raw source code for
a crate, the compiler will produce a massive AST with all macros expanded, all
modules inlined, etc. The primary entry point for this process is the
[`MacroExpander::fully_expand_fragment`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/struct.MacroExpander.html#method.fully_expand_fragment) method.
With few exceptions, we
use this method on the whole crate (see ["Eager Expansion"](eager-expansion.md)
below for more detailed discussion of edge case expansion issues).

At a high level, [`fully_expand_fragment`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/struct.MacroExpander.html#method.fully_expand_fragment) works in iterations.
We keep a
queue of unresolved macro invocations (i.e. macros we haven't found the
definition of yet).
We repeatedly try to pick a macro from the queue, resolve it, expand it, and integrate it back.
If we can't make progress in an iteration, this represents a compile error.
 Here is the [algorithm](https://github.com/rust-lang/rust/pull/53778#issuecomment-419224049):

1. Initialize a `queue` of unresolved macros.
2. Repeat until `queue` is empty (or we make no progress, which is an error):
   1. [Resolve](../name-resolution/basics.md) imports in our partially built crate as
      much as possible.
   2. Collect as many macro [`Invocation`s](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/struct.Invocation.html) as possible from our
      partially built crate (`fn`-like, attributes, derives) and add them to the queue.
   3. Dequeue the first element and attempt to resolve it.
   4. If it's resolved:
      1. Run the macro's expander function that consumes a [`TokenStream`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/tokenstream/struct.TokenStream.html) or
         AST and produces a [`TokenStream`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/tokenstream/struct.TokenStream.html) or [`AstFragment`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/enum.AstFragment.html) (depending on
         the macro kind).
         (A [`TokenStream`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/tokenstream/struct.TokenStream.html) is a collection of [`TokenTree`s](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/tokenstream/enum.TokenTree.html),
         each of which are a token (punctuation, identifier, or literal) or a
         delimited group (anything inside `()`/`[]`/`{}`)).
         - At this point, we know everything about the macro itself and can
           call [`set_expn_data`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.LocalExpnId.html#method.set_expn_data) to fill in its properties in the global
           data; that is the [hygiene](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/index.html) data associated with [`ExpnId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.ExpnId.html) (see
           [Hygiene](hygiene-and-hierarchies.md) below).
      2. Integrate that piece of AST into the currently-existing though
         partially-built AST.
         This is essentially where the "token-like mass"
         becomes a proper set-in-stone AST with side-tables.
         It happens as follows:
         - If the macro produces tokens (e.g. a proc macro), we parse into
           an AST, which may produce parse errors.
         - During expansion, we create [`SyntaxContext`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/hygiene/struct.SyntaxContext.html)s (hierarchy 2) (see
           [Hygiene](hygiene-and-hierarchies.md) below).
         - These two passes happen one after another on every AST fragment
           freshly expanded from a macro:
           - [`NodeId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/node_id/struct.NodeId.html)s are assigned by [`InvocationCollector`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/struct.InvocationCollector.html).
             This also collects new macro calls from this new AST piece and
             adds them to the queue.
           - [`DefCollector`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_resolve/def_collector/struct.DefCollector.html) creates ["Def paths"](../../the-hir-high-level-ir/identifiers-operations-and-bodies.md#identifiers-in-the-hir), assigns the
             corresponding [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html)s, and also builds the reduced graph
             (putting names into modules from the resolver's point of view).
      3. After expanding a single macro and integrating its output, continue
         to the next iteration of [`fully_expand_fragment`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/struct.MacroExpander.html#method.fully_expand_fragment).
   5. If it's not resolved:
      1. Put the macro back in the queue.
      2. Continue to next iteration...

## Error Recovery

If we make no progress in an iteration we have reached a compilation error
(e.g. an undefined macro). We attempt to recover from failures (i.e.
unresolved macros or imports) with the intent of generating diagnostics.
Failure recovery happens by expanding unresolved macros into
[`ExprKind::Err`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/ast/enum.ExprKind.html#variant.Err) and allows compilation to continue past the first error
so that `rustc` can report more errors than just the original failure.

## Name Resolution

Notice that name resolution is involved here: we need to resolve imports and
macro names in the above algorithm.
This is done in [`rustc_resolve::macros`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_resolve/macros/index.html), which resolves macro paths, validates
those resolutions, and reports various errors (e.g. "not found", "found, but
it's unstable", "expected x, found y").
However, we don't try to resolve other names yet.
This happens later, as we will see in the chapter: [Name Resolution](../name-resolution/basics.md).

Source: [`macro-expansion`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/macro-expansion.md#expansion-and-ast-integration).
