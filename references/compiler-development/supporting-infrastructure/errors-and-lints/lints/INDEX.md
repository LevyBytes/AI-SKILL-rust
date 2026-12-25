# Lints in the compiler

- Open when choosing between pre-expansion, early, late and MIR passes, or asking what built-in and tool lints are. [Lints: when they run and lint definition terms](when-lints-run-and-their-kinds.md).
- Open when implementing a built-in lint in `rustc_lint` or `rustc_lint_defs`. [Declaring a lint with `declare_lint!`](declaring-a-lint.md).
- Open when choosing a name that reads well after `allow`, such as `unused_variables`. [Lint naming](lint-naming.md).
- Open when a lint's default level changes with the edition, or the lint should exist only while a language feature is enabled. [Edition-gated and feature-gated lints](edition-and-feature-gated-lints.md).
- Open when a lint warns about code that a later version or edition will reject. [Future-incompatible lints: `@future_incompatible`](future-incompatible-lints.md).
- Open when several lints should be switched together, as `nonstandard_style` does. [Lint groups: `add_lint_group!`](lint-groups.md).
- Open when an old lint name must keep working with a warning through `register_renamed` or `register_removed`. [Renaming or removing a lint](renaming-or-removing-a-lint.md).
- Open when a lint must fire during parsing or macro expansion, before lint levels are known. [Linting early in the compiler with `buffer_lint`](linting-early-in-the-compiler.md).
- Open when asking how a declaration made with `declare_lint!` differs from the code that checks for it. [Lints vs. lint passes, and the `LintStore`](lint-store-and-lint-passes.md).
- Open when a lint or pass must be added to the `LintStore`, also from Clippy or another driver. [Registration of internal, builtin and driver lints](lint-registration.md).
- Open when asking why `BuiltinCombinedLateLintModPass` exists instead of many registered passes. [Compiler lint passes are combined into one pass](combined-lint-passes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
