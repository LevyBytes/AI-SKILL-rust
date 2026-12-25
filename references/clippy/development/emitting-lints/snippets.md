# Source snippets for a suggestion: the `snippet_*` functions

Snippets are pieces of the source code (as a string), they are extracted
generally using the various `snippet_*` functions from [`clippy_utils::source`](https://doc.rust-lang.org/nightly/nightly-rustc/clippy_utils/source/index.html).

If you're using the snippets _not_ to build a suggestion, it's usually
enough to use [`snippet`](https://doc.rust-lang.org/beta/nightly-rustc/clippy_utils/source/fn.snippet.html) -- it accepts the span of the item, and
also a fallback string (see [Fallback string](#fallback-string)).

For example, if you want to know how an item looks (and you know the item's
span), you could use `snippet(cx, span, "_")`.

If you do use the snippet for a suggestion, it's recommended to use
[`snippet_with_applicability`](https://doc.rust-lang.org/beta/nightly-rustc/clippy_utils/source/fn.snippet_with_applicability.html) instead. This is so that Clippy can reduce the
[applicability](automatic-fix-suggestions.md#applicability) of the suggestion in case it couldn't extract
the snippet "cleanly" -- see the function's documentation for more information.

It's often necessary to create multiple snippets to build a suggestion, in which
case you'll have the following pattern:

```rust
// inside `span_lint_and_then`

// 1. Create initial applicability.
let mut app = Applicability::MachineApplicable;

// 2. Use it to create all the snippets
let foo_snippet = snippet_with_applicability(cx, foo.span, "_", &mut app);
let bar_snippet = snippet_with_applicability(cx, bar.span, "_", &mut app);
let sugg = format!("{foo_snippet} + {bar_snippet}"); // or whatever

// 3. Use it to emit the final suggestion
diag.span_suggestion(span, msg, sugg, app);
```

## Fallback string

This is the string that is used for the snippet when the source code that the
span points to is unavailable. That mostly only happens when proc-macros
mishandle spans -- see [the section on proc-macros](../macro-expansions/is-from-proc-macro.md#the-is_from_proc_macro-function).

Most of the time, the snippets in a suggestion come from a (span of a) single
expression, and so `"_"` is an appropriate fallback string. If you instead
find yourself suggesting to insert multiple statements, or a block--basically
anything "big"--then consider using `".."` instead.

Source: [`emitting_lints`](https://doc.rust-lang.org/1.100.1/clippy/development/emitting_lints.html#snippets).
