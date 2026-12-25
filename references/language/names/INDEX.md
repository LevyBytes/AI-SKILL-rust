# Names

- Open when asking what counts as a named entity and which syntax introduces one. [Names and explicitly declared entities](names-and-explicitly-declared-entities.md).
- Open when a name such as `u8`, a built-in attribute or the lifetime `'static` exists without a declaration in the source. [Implicitly declared entities](implicitly-declared-entities.md).
- Open when two items with the same name do or do not collide. [Namespaces: types, values, macros, lifetimes and labels](namespaces.md).
- Open when a field has the same name as a method or variable, and lookup rules differ. [Named entities without a namespace: fields and use declarations](named-entities-without-a-namespace.md).
- Open when a bang macro and an attribute share a name such as `cfg`. [Sub-namespaces of the macro namespace](sub-namespaces.md).
- Open when a variable, item, generic parameter, lifetime, loop label or `Self` is not visible at some place, or is shadowed there. [Scopes of names](scopes/INDEX.md).
- Open when asking why a name is available without `use`, or how `no_std` and `no_implicit_prelude` change that. [Preludes](preludes/INDEX.md).
- Open when writing a path such as `crate::a`, `super::b`, `Self::C`, `<T as Trait>::name` or `Vec::<u8>::new`, and its form or meaning is in question. [Paths](paths/INDEX.md).
- Open when E0659 reports an ambiguous name, or when the order in which imports, globs, macros and built-in attributes are looked up matters. [Name resolution](name-resolution/INDEX.md).
- Open when an item is reported as private and the rules for access from parent and child modules are needed. [Visibility and privacy](visibility-and-privacy.md).
- Open when an item should be visible in part of a crate only. [`pub(in path)`, `pub(crate)`, `pub(super)`, and `pub(self)`](pub-in-path-pub-crate-and-pub-super.md).
- Open when a public path should lead to an item in a private module. [Re-exporting and visibility](re-exporting-and-visibility.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
