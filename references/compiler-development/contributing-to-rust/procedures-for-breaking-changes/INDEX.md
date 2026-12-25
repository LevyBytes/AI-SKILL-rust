# Procedures for breaking changes

- Open when deciding whether a change counts as a bug fix and what must happen before it becomes an error. [Procedures for breaking changes: motivation, steps and tracking issue](when-and-how-to-break-code.md).
- Open when declaring a `@future_incompatible` lint, limiting its reach or asking whether an immediate error is acceptable. [Issuing future compatibility warnings](issuing-future-compatibility-warnings.md).
- Open when a future-compatibility warning has shipped for a cycle and its final comment period begins. [Stabilization of a breaking change: convert to error, revert or defer](deciding-the-fate-of-the-warning.md).
- Open when a future-compatibility warning becomes a hard error and its name must be unregistered. [Removing a lint: its definition and the list of removed lints](removing-the-lint-definition.md).
- Open when calls such as `add_lint` must now report an ordinary error with its own code. [Removing a lint: update the places that issue it, and the tests](turning-lint-sites-into-errors.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
