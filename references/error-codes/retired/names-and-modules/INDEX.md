# Retired error codes: imports, names and visibility

- Open when older compiler output shows E0412 for a misspelled, undeclared or not imported type name. [Retired error code E0412: a type name that is not in scope](e0412.md).
- Open when older compiler output shows E0429 for `use std::fmt::self;` without braces. [Retired error code E0429: `self` alone at the end of `use`](e0429.md).
- Open when older compiler output shows E0430 for a brace list that names `self` two times. [Retired error code E0430: `self` listed twice in one `use`](e0430.md).
- Open when older compiler output shows E0431 for `use {self};`, which imports the current module into itself. [Retired error code E0431: an invalid `self` import](e0431.md).
- Open when older compiler output shows E0253 for a `use` of a type that belongs to a trait. [Retired error code E0253: importing an item that cannot be imported](e0253.md).
- Open when older compiler output shows E0251 for two items of one name imported without `as`. [Retired error code E0251: two imports with one name](e0251.md).
- Open when older compiler output shows E0256 for an import whose name a local type or submodule already has. [Retired error code E0256: an import that clashes with a local type or module](e0256.md).
- Open when older compiler output shows E0154 for a `use` that follows a `let` or an expression in the same block. [Retired error code E0154: `use` after other statements](e0154.md).
- Open when older compiler output shows E0466 for `#[macro_use(...)]` with a list that is not plain macro names. [Retired error code E0466: a malformed `macro_use` import](e0466.md).
- Open when older compiler output shows E0445 for a public item whose bound names a private trait. [Retired error code E0445: a private trait in a public bound](e0445.md).
- Open when older compiler output shows E0447 for `pub` on an item declared in a function body. [Retired error code E0447: `pub` inside a function](e0447.md).
- Open when older compiler output shows E0448 for `pub` on a variant of a public enum. [Retired error code E0448: `pub` inside a public enum](e0448.md).
- Open when older compiler output shows E0578 for `pub(in path)` when a macro hides the module. [Retired error code E0578: a visibility path whose module cannot be found](e0578.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
