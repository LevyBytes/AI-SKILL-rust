# Macro expansions in a lint

- Open when users report false positives in code they did not write, or line and column checks seem tempting. [Why lints skip code from macros](why-lints-skip-macro-code.md).
- Open when checking whether an expression came from a macro, or whether two expressions came from the same one. [`Span::from_expansion` and `Span::ctxt`](span-from-expansion-and-ctxt.md).
- Open when a lint should cover the user's own macros but not those of a dependency. [`in_external_macro`: skipping macros from other crates](in-external-macro.md).
- Open when `from_expansion` returns false for generated code, as with `quote_spanned!`. [`is_from_proc_macro`: detecting procedural macros that reuse input spans](is-from-proc-macro.md).
- Open when adding cases with `external!` and `with_span!` from the auxiliary crate. [Testing a lint against macro code with `proc_macros`](testing-with-macro-expansions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
