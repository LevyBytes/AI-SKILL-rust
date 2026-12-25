# Change categories: every listed change as major, minor or possibly-breaking

All of the policies listed below are categorized by the level of change:

* **Major change**: a change that requires a major SemVer bump.
* **Minor change**: a change that requires only a minor SemVer bump.
* **Possibly-breaking change**: a change that some projects may consider major
  and others consider minor.

The "Possibly-breaking" category covers changes that have the *potential* to
break during an update, but may not necessarily cause a breakage. The impact
of these changes should be considered carefully. The exact nature will depend
on the change and the principles of the project maintainers.

Some projects may choose to only bump the patch number on a minor change. It
is encouraged to follow the SemVer spec, and only apply bug fixes in patch
releases. However, a bug fix may require an API change that is marked as a
"minor change", and shouldn't affect compatibility. This guide does not take a
stance on how each individual "minor change" should be treated, as the
difference between minor and patch changes are conventions that depend on the
nature of the change.

Some changes are marked as "minor", even though they carry the potential risk
of breaking a build. This is for situations where the potential is extremely
low, and the potentially breaking code is unlikely to be written in idiomatic
Rust, or is specifically discouraged from use.

This guide uses the terms "major" and "minor" assuming this relates to a
"1.0.0" release or later. Initial development releases starting with "0.y.z"
can treat changes in "y" as a major release, and "z" as a minor release.
"0.0.z" releases are always major changes. This is because Cargo uses the
convention that only changes in the left-most non-zero component are
considered incompatible.

* API compatibility
    * Items
        * [Major: renaming/moving/removing any public items](adding-removing-and-renaming-public-items.md)
        * [Minor: adding new public items](adding-removing-and-renaming-public-items.md)
    * Types
        * [Major: Changing the alignment, layout, or size of a well-defined type](type-layout/well-defined-type-layout.md)
    * Structs
        * [Major: adding a private struct field when all current fields are public](structs-and-enums/adding-a-field-when-all-are-public.md)
        * [Major: adding a public field when no private field exists](structs-and-enums/adding-a-field-when-all-are-public.md)
        * [Minor: adding or removing private fields when at least one already exists](structs-and-enums/private-fields-when-one-exists.md)
        * [Minor: going from a tuple struct with all private fields (with at least one field) to a normal struct, or vice versa](structs-and-enums/tuple-struct-to-normal-struct.md)
    * Enums
        * [Major: adding new enum variants (without `non_exhaustive`)](structs-and-enums/new-enum-variants-and-variant-fields.md)
        * [Major: adding new fields to an enum variant](structs-and-enums/new-enum-variants-and-variant-fields.md)
    * Traits
        * [Major: adding a non-defaulted trait item](traits-and-implementations/adding-trait-items.md)
        * [Major: any change to trait item signatures](traits-and-implementations/trait-item-signatures.md)
        * [Possibly-breaking: adding a defaulted trait item](traits-and-implementations/adding-trait-items.md)
        * [Major: adding a trait item that makes the trait non-object safe](traits-and-implementations/trait-item-that-breaks-object-safety.md)
        * [Major: adding a type parameter without a default](traits-and-implementations/trait-type-parameters.md)
        * [Minor: adding a defaulted trait type parameter](traits-and-implementations/trait-type-parameters.md)
    * Implementations
        * [Possibly-breaking change: adding any inherent items](traits-and-implementations/adding-inherent-items.md)
    * Generics
        * [Major: tightening generic bounds](generics/tightening-and-loosening-bounds.md)
        * [Minor: loosening generic bounds](generics/tightening-and-loosening-bounds.md)
        * [Minor: adding defaulted type parameters](generics/defaulted-type-parameters.md)
        * [Minor: generalizing a type to use generics (with identical types)](generics/generalizing-types.md)
        * [Major: generalizing a type to use generics (with possibly different types)](generics/generalizing-types.md)
        * [Minor: changing a generic type to a more generic type](generics/generalizing-types.md)
        * [Major: capturing more generic parameters in RPIT](generics/captures-in-returned-impl-trait.md)
    * Functions
        * [Major: adding/removing function parameters](functions/adding-or-removing-parameters.md)
        * [Possibly-breaking: introducing a new function type parameter](functions/new-type-parameter.md)
        * [Minor: generalizing a function to use generics (supporting original type)](functions/generic-parameter-that-accepts-the-original-type.md)
        * [Major: generalizing a function to use generics with type mismatch](functions/generic-parameter-with-type-mismatch.md)
        * [Minor: making an `unsafe` function safe](functions/making-an-unsafe-function-safe.md)
    * Attributes
        * [Major: switching from `no_std` support to requiring `std`](toolchain-features-and-dependencies/no-std-and-platform-requirements.md)
        * [Major: adding `non_exhaustive` to an existing enum, variant, or struct with no private fields](structs-and-enums/adding-non-exhaustive.md)
* Tooling and environment compatibility
    * [Possibly-breaking: changing the minimum version of Rust required](toolchain-features-and-dependencies/minimum-rust-version.md)
    * [Possibly-breaking: changing the platform and environment requirements](toolchain-features-and-dependencies/no-std-and-platform-requirements.md)
    * [Minor: introducing new lints](toolchain-features-and-dependencies/introducing-new-lints.md)
    * Cargo
        * [Minor: adding a new Cargo feature](toolchain-features-and-dependencies/adding-and-removing-cargo-features.md)
        * [Major: removing a Cargo feature](toolchain-features-and-dependencies/adding-and-removing-cargo-features.md)
        * [Major: removing a feature from a feature list if that changes functionality or public items](toolchain-features-and-dependencies/adding-and-removing-cargo-features.md)
        * [Possibly-breaking: removing an optional dependency](toolchain-features-and-dependencies/removing-an-optional-dependency.md)
        * [Minor: changing dependency features](toolchain-features-and-dependencies/adding-dependencies-and-their-features.md)
        * [Minor: adding dependencies](toolchain-features-and-dependencies/adding-dependencies-and-their-features.md)
* [Application compatibility](application-compatibility.md)

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#change-categories).
