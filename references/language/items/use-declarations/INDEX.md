# Use declarations

- Open when writing a `use` line and asking which forms exist and where it may stand. [Use declarations: syntax and kinds of imports](use-declarations.md).
- Open when an imported name should be reachable from outside the module, or two imports of a name conflict in visibility. [`use` Visibility: re-exporting with `pub use`](use-visibility.md).
- Open when an import is rejected because it names an associated item, or behaves differently in the 2015 edition. [`use` Paths: what can be imported](use-paths.md).
- Open when two imports share a name, or when a trait is needed only for its methods. [`as` renames and underscore imports](as-renames-and-underscore-imports.md).
- Open when grouping imports as `use a::{b, c::d}`, including nested groups. [Brace syntax for importing several names](brace-syntax.md).
- Open when importing a module together with its members, or when `{self}` imports only one of two items with the same name. [`self` imports](self-imports.md).
- Open when `use path::*` brings in too much, is shadowed by another name, or is rejected. [Glob imports](glob-imports.md).
- Open when `use crate` or `use self` is an error without a new name. [Restrictions on `crate` and `self` imports](restrictions-on-crate-and-self-imports.md).
- Open when importing a parent module, importing variants through a type alias, or defining the same name twice fails. [Restrictions on `super`, enum variants and names](restrictions-on-super-enum-variants-and-names.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
