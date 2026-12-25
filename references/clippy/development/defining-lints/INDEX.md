# Defining and registering a lint

- Open when deciding whether a new lint belongs to a group such as `methods` or `loops`, and what to call it. [Before defining a lint: its type and its name](lint-types-and-names.md).
- Open when choosing `--pass`, `--type` and `--category`, and seeing which source files change. [Creating a standalone or typed lint with `cargo dev new_lint`](add-and-register-the-lint.md).
- Open when a generated declaration has to be filled in with its explanation, version, group and default text. [The `declare_clippy_lint!` macro](declare-clippy-lint-macro.md).
- Open when a lint was written without the generator and its pass is not being run. [Registering a lint by hand: `cargo dev update_lints` and `late_lint_methods!`](registering-a-lint-by-hand.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
