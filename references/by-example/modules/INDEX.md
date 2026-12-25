# Modules

Rust provides a powerful module system that can be used to hierarchically split
code in logical units (modules), and manage visibility (public/private) between
them.

A module is a collection of items: functions, structs, traits, `impl` blocks,
and even other modules.

- Open when an item or a struct field of a module cannot be used from outside, or a path should start at the parent or the current module. [Visibility of items and struct fields, and paths with `super` and `self`](visibility-of-items-structs-super-and-self.md).
- Open when importing a function under another name with `as`, or shadowing one inside a block. [The `use` declaration](the-use-declaration.md).
- Open when splitting nested modules into files and folders. [File hierarchy for modules](file-hierarchy.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`mod`](https://doc.rust-lang.org/1.100.1/rust-by-example/mod.html).
