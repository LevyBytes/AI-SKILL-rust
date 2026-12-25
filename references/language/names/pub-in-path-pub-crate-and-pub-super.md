# `pub(in path)`, `pub(crate)`, `pub(super)`, and `pub(self)`

r[vis.scoped]

r[vis.scoped.intro]
In addition to public and private, Rust allows users to declare an item as visible only within a given scope. The rules for `pub` restrictions are as follows:

r[vis.scoped.in]

- `pub(in path)` makes an item visible within the provided `path`. `path` must be a simple path which resolves to an ancestor module of the item whose visibility is being declared. Each identifier in `path` must refer directly to a module (not to a name introduced by a `use` statement).

r[vis.scoped.crate]

- `pub(crate)` makes an item visible within the current crate.

r[vis.scoped.super]

- `pub(super)` makes an item visible to the parent module. This is equivalent to `pub(in super)`.

r[vis.scoped.self]

- `pub(self)` makes an item visible to the current module. This is equivalent to `pub(in self)` or not using `pub` at all.

r[vis.scoped.edition2018]

> [!EDITION-2018]
> Starting with the 2018 edition, paths for `pub(in path)` must start with `crate`, `self`, or `super`. The 2015 edition may also use paths starting with `::` or modules from the crate root.

Here's an example:

The full example is in [pub-in-path-pub-crate-and-pub-super-example.rs](../../../assets/language/pub-in-path-pub-crate-and-pub-super-example.rs), 47 lines. It is marked `edition2015` upstream.

> [!NOTE]
> This syntax only adds another restriction to the visibility of an item. It does not guarantee that the item is visible within all parts of the specified scope. To access an item, all of its parent items up to the current scope must still be visible as well.

Source: [`visibility-and-privacy`](https://doc.rust-lang.org/1.100.1/reference/visibility-and-privacy.html#pubin-path-pubcrate-pubsuper-and-pubself).
