# Keyword `Self` (the implementing type)

The implementing type within a [`trait`](trait-keyword.md) or [`impl`](impl-keyword.md) block, or the current type within a type
definition.

Within a type definition:

```rust
# #![allow(dead_code)]
struct Node {
    elem: i32,
    // `Self` is a `Node` here.
    next: Option<Box<Self>>,
}
```

In an [`impl`](impl-keyword.md) block:

```rust
struct Foo(i32);

impl Foo {
    fn new() -> Self {
        Self(0)
    }
}

assert_eq!(Foo::new().0, Foo(0).0);
```

Generic parameters are implicit with `Self`:

```rust
# #![allow(dead_code)]
struct Wrap<T> {
    elem: T,
}

impl<T> Wrap<T> {
    fn new(elem: T) -> Self {
        Self { elem }
    }
}
```

In a [`trait`](trait-keyword.md) definition and related [`impl`](impl-keyword.md) block:

```rust
trait Example {
    fn example() -> Self;
}

struct Foo(i32);

impl Example for Foo {
    fn example() -> Self {
        Self(42)
    }
}

assert_eq!(Foo::example().0, Foo(42).0);
```

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1478).
