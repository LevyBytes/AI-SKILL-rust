# SemVer compatibility of feature changes

Enabling a feature should not introduce a SemVer-incompatible change. For
example, the feature shouldn't change an existing API in a way that could
break existing uses. More details about what changes are compatible can be
found in the [SemVer Compatibility chapter](../sem-ver-compatibility/how-to-read-this-guide.md).

Care should be taken when adding and removing feature definitions and optional
dependencies, as these can sometimes be backwards-incompatible changes. More
details can be found in the [Cargo section](../sem-ver-compatibility/toolchain-features-and-dependencies/adding-and-removing-cargo-features.md) of the SemVer
Compatibility chapter. In short, follow these rules:

* The following is usually safe to do in a minor release:
  * Add a [new feature](../sem-ver-compatibility/toolchain-features-and-dependencies/adding-and-removing-cargo-features.md) or [optional dependency](../sem-ver-compatibility/toolchain-features-and-dependencies/adding-dependencies-and-their-features.md).
  * [Change the features used on a dependency](../sem-ver-compatibility/toolchain-features-and-dependencies/adding-dependencies-and-their-features.md).
* The following should usually **not** be done in a minor release:
  * [Remove a feature](../sem-ver-compatibility/toolchain-features-and-dependencies/adding-and-removing-cargo-features.md) or [optional dependency](../sem-ver-compatibility/toolchain-features-and-dependencies/removing-an-optional-dependency.md).
  * [Moving existing public code behind a feature](../sem-ver-compatibility/adding-removing-and-renaming-public-items.md).
  * [Remove a feature from a feature list](../sem-ver-compatibility/toolchain-features-and-dependencies/adding-and-removing-cargo-features.md).

See the links for caveats and examples.

Source: [`features`](https://doc.rust-lang.org/1.100.1/cargo/reference/features.html#semver-compatibility).
