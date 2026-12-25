# Paths

- Open when a path in an attribute, `pub(in ...)` or `use` may not contain generic arguments. [Paths: segments and simple paths](simple-paths.md).
- Open when writing `Vec::<u8>::new`, or when the order of lifetime, type and const arguments matters. [Paths in expressions: generic arguments and turbofish](paths-in-expressions.md).
- Open when several traits offer the same associated item, or a path must name a type without a simple name. [Qualified paths: `<T as Trait>::name`](qualified-paths.md).
- Open when a path must start from an external crate and not from a local module of the same name. [Path qualifiers: `::` for global paths](global-paths.md).
- Open when a path should start at the current module, or ends in `::self`. [Path qualifiers: `self`](self-module.md).
- Open when referring to the current type inside a trait, `impl`, struct or enum definition. [Path qualifiers: `Self` for the implementing type](self-type.md).
- Open when a path climbs to a parent module, possibly several levels. [Path qualifiers: `super`](super-module.md).
- Open when a path should start at the crate root, also from inside an exported macro. [Path qualifiers: `crate` and `$crate`](crate-and-dollar-crate.md).
- Open when a tool or macro needs the one full name of an item, or asks which items have none. [Canonical paths](canonical-paths.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
