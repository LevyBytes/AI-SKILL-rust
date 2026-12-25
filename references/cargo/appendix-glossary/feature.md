# Glossary: the meanings of feature

The meaning of *feature* depends on the context:

- A [*feature*](../cargo-reference/features/defining-features.md) is a named flag which allows for conditional
  compilation. A feature can refer to an optional dependency, or an arbitrary
  name defined in a `Cargo.toml` [manifest](manifest-and-lock-file.md#manifest) that can be checked
  within source code.

- Cargo has [*unstable feature flags*](../cargo-reference/unstable-features/enabling-unstable-features.md) which can be used to
  enable experimental behavior of Cargo itself.

- The Rust compiler and Rustdoc have their own unstable feature flags (see
  [The Unstable Book](../../unstable-features/the-unstable-book.md) and [The Rustdoc
  Book](../../rustdoc/unstable-features/nightly-gated-functionality.md)).

- CPU targets have [*target features*](../../language/attributes/code-generation/target-features/the-target-feature-attribute.md#the-target_feature-attribute) which specify
  capabilities of a CPU.

Source: [`glossary`](https://doc.rust-lang.org/1.100.1/cargo/appendix/glossary.html#feature).
