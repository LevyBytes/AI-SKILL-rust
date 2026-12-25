# Importing Items with the Glob Operator `*`

If we want to bring _all_ public items defined in a path into scope, we can
specify that path followed by the `*` glob operator:

```rust
use std::collections::*;
```

This `use` statement brings all public items defined in `std::collections` into
the current scope. Be careful when using the glob operator! Glob can make it
harder to tell what names are in scope and where a name used in your program
was defined. Additionally, if the dependency changes its definitions, what
you’ve imported changes as well, which may lead to compiler errors when you
upgrade the dependency if the dependency adds a definition with the same name
as a definition of yours in the same scope, for example.

The glob operator is often used when testing to bring everything under test into
the `tests` module; we’ll talk about that in [“How to Write
Tests”](../writing-automated-tests/how-to-write-tests.md#how-to-write-tests) in Chapter 11. The glob operator is also
sometimes used as part of the prelude pattern: See [the standard library
documentation](../../std/prelude-module.md#other-preludes) for more
information on that pattern.

Source: [`ch07-04`](https://doc.rust-lang.org/1.100.1/book/ch07-04-bringing-paths-into-scope-with-the-use-keyword.html#importing-items-with-the-glob-operator).
