# Public items: renaming, moving or removing is major, adding new ones is minor

## Major: renaming/moving/removing any public items

The absence of a publicly exposed [item](../../../language/items/items.md) will cause any uses of that item to
fail to compile.

```rust,ignore
// MAJOR CHANGE

///////////////////////////////////////////////////////////
// Before
pub fn foo() {}

///////////////////////////////////////////////////////////
// After
// ... item has been removed

///////////////////////////////////////////////////////////
// Example usage that will break.
fn main() {
    updated_crate::foo(); // Error: cannot find function `foo`
}
```

This includes adding any sort of [`cfg` attribute](../../../language/conditional-compilation/the-cfg-attribute.md) which can change which
items or behavior is available based on [conditional compilation](../../../language/conditional-compilation/configuration-predicates.md).

Mitigating strategies:

* Mark items to be removed as [deprecated](../../../language/attributes/diagnostics/the-deprecated-attribute.md#the-deprecated-attribute), and then remove them at a later
  date in a SemVer-breaking release.
* Mark renamed items as [deprecated](../../../language/attributes/diagnostics/the-deprecated-attribute.md#the-deprecated-attribute), and use a [`pub use`](../../../language/items/use-declarations/use-declarations.md) item to re-export
  to the old name.

## Minor: adding new public items

Adding new, public [items](../../../language/items/items.md) is a minor change.

```rust,ignore
// MINOR CHANGE

///////////////////////////////////////////////////////////
// Before
// ... absence of item

///////////////////////////////////////////////////////////
// After
pub fn foo() {}

///////////////////////////////////////////////////////////
// Example use of the library that will safely work.
// `foo` is not used since it didn't previously exist.
```

Note that in some rare cases this can be a **breaking change** due to glob
imports. For example, if you add a new trait, and a project has used a glob
import that brings that trait into scope, and the new trait introduces an
associated item that conflicts with any types it is implemented on, this can
cause a compile-time error due to the ambiguity. Example:

```rust,ignore
// Breaking change example

///////////////////////////////////////////////////////////
// Before
// ... absence of trait

///////////////////////////////////////////////////////////
// After
pub trait NewTrait {
    fn foo(&self) {}
}

impl NewTrait for i32 {}

///////////////////////////////////////////////////////////
// Example usage that will break.
use updated_crate::*;

pub trait LocalTrait {
    fn foo(&self) {}
}

impl LocalTrait for i32 {}

fn main() {
    123i32.foo(); // Error:  multiple applicable items in scope
}
```

This is not considered a major change because conventionally glob imports are
a known forwards-compatibility hazard. Glob imports of items from external
crates should be avoided.

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#item-remove).
