# What are editions, and moving a project to a new one

- Open when asking why crates of different editions work together, and what an edition may change. [What are Editions?](what-are-editions.md).
- Open when running `cargo new --edition`, or changing the `edition` key by hand. [Creating a new project with a chosen edition](creating-a-new-project.md).

## Transitioning an existing project to a new edition

- Open when upgrading a package with `cargo update` and `cargo fix --edition`, before changing `Cargo.toml`. [Transitioning an existing project to a new edition: updating dependencies and code](migrating-with-cargo-fix.md).
- Open when the automatic fixes are done, and the `edition` key, `cargo test` and `cargo fmt` come next. [Enabling the new edition, testing your code and reformatting with rustfmt](enabling-testing-and-reformatting.md).
- Open when trying an edition that exists only on nightly, with `cargo-features`. [Migrating to an unstable edition](migrating-to-an-unstable-edition.md).

## Advanced migration strategies

- Open when `cargo fix --edition` backs out its changes, or lints should be applied one at a time. [How migrations work, and partial migration with broken code](how-migrations-work-and-broken-code.md).
- Open when code depends on features or target platforms, or packages and targets are upgraded step by step. [Migrating multiple configurations and a large project or workspace](migrating-configurations-and-workspaces.md).
- Open when an upgrade leaves errors in places that `cargo fix` does not change. [Migrating macros, documentation tests and generated code](migrating-macros-doctests-and-generated-code.md).
- Open when upgrading code that is built by calling `rustc` directly or by another build system. [Migrating non-Cargo projects](migrating-non-cargo-projects.md).
- Open when old style should be modernized after an upgrade with `cargo fix --edition-idioms`, and its known problems matter. [Writing idiomatic code in a new edition](writing-idiomatic-code-in-a-new-edition.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
