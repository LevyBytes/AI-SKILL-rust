# Emitting a lint

- Open when implementing `check_expr` and choosing among `span_lint`, `span_lint_and_help`, `span_lint_and_sugg` and `span_lint_and_then`. [Emitting a lint from a `LateLintPass` method](emitting-from-a-lint-pass.md).
- Open when building replacement code and picking its `Applicability`. [Suggestions that `cargo clippy --fix` can apply](automatic-fix-suggestions.md).
- Open when deciding how a diagnostic should tell the user what is wrong and what to do. [Choosing between a note, a help message and a suggestion](notes-help-messages-or-suggestions.md).
- Open when the user's original code has to appear inside a replacement, with macros and missing sources handled. [Source snippets for a suggestion: the `snippet_*` functions](snippets.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
