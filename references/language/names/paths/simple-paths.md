# Paths: segments and simple paths

## Paths

r[paths]

r[paths.intro]
A *path* is a sequence of one or more path segments separated by `::` tokens. Paths are used to refer to [items](../../items/items.md), values, [types](../../type-system/types/types.md), [macros](../../macros/macros-and-macro-rules-syntax.md), and [attributes](../../attributes/attributes.md).

Two examples of simple paths consisting of only identifier segments:

```rust,ignore
x;
x::y::z;
```

## Types of paths: Simple paths

r[paths.simple]

r[paths.simple.syntax]

```grammar,paths
SimplePath ->
    `::`? SimplePathSegment (`::` SimplePathSegment)*

SimplePathSegment ->
    IDENTIFIER | `super` | `self` | `crate` | `$crate`
```

r[paths.simple.intro]
Simple paths are used in [visibility](../visibility-and-privacy.md) markers, [attributes](../../attributes/attributes.md), [macros](../../macros/macros-and-macro-rules-syntax.md), and [`use`](../../items/use-declarations/use-declarations.md) items. For example:

```rust
use std::io::{self, Write};
mod m {
    #[clippy::cyclomatic_complexity = "0"]
    pub (in super) fn f1() {}
}
```

Source: [`paths`](https://doc.rust-lang.org/1.100.1/reference/paths.html).
