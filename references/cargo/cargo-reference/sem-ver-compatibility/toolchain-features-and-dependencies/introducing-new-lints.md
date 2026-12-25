# Minor: introducing new lints

Some changes to a library may cause new lints to be triggered in users of that library.
This should generally be considered a compatible change.

```rust,ignore,dont-deny
// MINOR CHANGE

///////////////////////////////////////////////////////////
// Before
pub fn foo() {}

///////////////////////////////////////////////////////////
// After
#[deprecated]
pub fn foo() {}

///////////////////////////////////////////////////////////
// Example use of the library that will safely work.

fn main() {
    updated_crate::foo(); // Warning: use of deprecated function
}
```

Beware that it may be possible for this to technically cause a project to fail if they have explicitly denied the warning, and the updated crate is a direct dependency.
Denying warnings should be done with care and the understanding that new lints may be introduced over time.
However, library authors should be cautious about introducing new warnings and may want to consider the potential impact on their users.

The following lints are examples of those that may be introduced when updating a dependency:

* [`deprecated`](../../../../compiler/lint-list/attributes-and-macros/deprecated-lint.md) --- Introduced when a dependency adds the [`#[deprecated]` attribute](../../../../language/attributes/diagnostics/the-deprecated-attribute.md#the-deprecated-attribute) to an item you are using.
* [`unused_must_use`](../../../../compiler/lint-list/unused-code/unused-must-use-lint.md) --- Introduced when a dependency adds the [`#[must_use]` attribute](../../../../language/attributes/diagnostics/must-use-syntax-messages-and-types.md) to an item where you are not consuming the result.
* [`unused_unsafe`](../../../../compiler/lint-list/unused-code/unused-unsafe-lint.md) --- Introduced when a dependency *removes* the `unsafe` qualifier from a function, and that is the only unsafe function called in an unsafe block.

Additionally, updating `rustc` to a new version may introduce new lints.

Transitive dependencies which introduce new lints should not usually cause a failure because Cargo uses [`--cap-lints`](../../../../compiler/lints/capping-lints.md) to suppress all lints in dependencies.

Mitigating strategies:

* If you build with warnings denied, understand you may need to deal with resolving new warnings whenever you update your dependencies.
  If using RUSTFLAGS to pass `-Dwarnings`, also add the `-A` flag to allow lints that are likely to cause issues, such as `-Adeprecated`.
* Introduce deprecations behind a [feature](../../features/defining-features.md).
  For example `#[cfg_attr(feature = "deprecated", deprecated="use bar instead")]`.
  Then, when you plan to remove an item in a future SemVer breaking change, you can communicate with your users that they should enable the `deprecated` feature *before* updating to remove the use of the deprecated items.
  This allows users to choose when to respond to deprecations without needing to immediately respond to them.
  A downside is that it can be difficult to communicate to users that they need to take these manual steps to prepare for a major update.

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#new-lints).
