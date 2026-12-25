# Diagnostic attributes

- Open when silencing a lint or turning it into an error for one item or a whole crate. [Diagnostic attributes: lint levels set by `allow`, `expect`, `warn`, `deny` and `forbid`](lint-levels-allow-expect-warn-deny-forbid.md).
- Open when nested lint attributes disagree, or an inner `allow` is rejected with an error. [Overriding lint levels and `forbid`](overriding-lint-levels-and-forbid.md).
- Open when documenting why a lint was silenced so that the text shows up in compiler output. [Lint reasons: the `reason` parameter](lint-reasons.md).
- Open when a silenced lint should warn again once the code no longer triggers it. [The `#[expect]` attribute](the-expect-attribute.md).
- Open when changing the level of several related lints with one name, or when the crate-wide `warnings` group behaves unexpectedly. [Lint groups such as `unused` and `warnings`](lint-groups.md).
- Open when naming a lint of Clippy or rustdoc in an attribute, or when a scoped lint name is unknown to the compiler. [Tool lint attributes such as `clippy::` lints](tool-lint-attributes.md).
- Open when marking a public item as outdated with a `since` version and a `note` about its replacement. [The `deprecated` attribute](the-deprecated-attribute.md).
- Open when ignoring a returned struct or enum should warn, or when a warning needs explanatory text. [The `must_use` attribute: syntax, messages and use on types](must-use-syntax-messages-and-types.md).
- Open when an ignored function result or an ignored `impl Trait` or `dyn Trait` value should warn, including trait methods. [`must_use` on functions and traits](must-use-on-functions-and-traits.md).
- Open when a result is dropped on purpose with `let _ =`, or when the lint fails to fire inside a larger expression. [Suppressing the `unused_must_use` lint](suppressing-the-unused-must-use-lint.md).
- Open when a library should show its own error text if a trait bound is not satisfied. [The `diagnostic` tool attribute namespace and `diagnostic::on_unimplemented`](the-diagnostic-on-unimplemented-attribute.md).
- Open when a compiler error points users at an internal blanket `impl` that they should not follow. [The `diagnostic::do_not_recommend` attribute](the-diagnostic-do-not-recommend-attribute.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
