# SemVer compatibility

- Open when asking how binding these rules are and what the before, after and usage parts of each example show. [SemVer compatibility: scope of the guidelines and how the API compatibility examples work](how-to-read-this-guide.md).
- Open when scanning the complete list to classify one release, before reading the page on a single change. [Change categories: every listed change as major, minor or possibly-breaking](change-categories.md).
- Open when a function, type or module leaves or joins the public API, including the glob import conflict. [Public items: renaming, moving or removing is major, adding new ones is minor](adding-removing-and-renaming-public-items.md).
- Open when a release adds, removes or changes a `repr` attribute, or alters the size, alignment or field order of a public type. [SemVer: `repr` attributes and type layout](type-layout/INDEX.md).
- Open when a release adds or removes fields or variants, or marks a type `#[non_exhaustive]`. [SemVer: struct fields and enum variants](structs-and-enums/INDEX.md).
- Open when a release adds or changes trait items, trait type parameters or inherent methods. [SemVer: traits and implementations](traits-and-implementations/INDEX.md).
- Open when a release changes bounds or type parameters of a type, or what a returned `impl Trait` captures. [SemVer: generic types and bounds](generics/INDEX.md).
- Open when a release changes the parameters, generics or safety of a public function. [SemVer: function signatures](functions/INDEX.md).
- Open when a release raises the Rust version, drops a platform or `no_std`, triggers new lints, or changes Cargo features or dependencies. [SemVer: toolchain, Cargo features and dependencies](toolchain-features-and-dependencies/INDEX.md).
- Open when the package is a program with a command line and it is unclear what counts as a breaking change. [Application compatibility: versions of binaries](application-compatibility.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
