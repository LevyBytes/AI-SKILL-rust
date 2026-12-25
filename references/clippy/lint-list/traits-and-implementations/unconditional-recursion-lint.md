# `clippy::unconditional_recursion` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.77.0.

Message: detect unconditional recursion in some traits implementation

## What it does

Checks that there isn't an infinite recursion in trait
implementations.

## Why is this bad?

Infinite recursion in trait implementation will either cause crashes
or result in an infinite loop, and it is hard to detect.

## Example

```rust,no_run
enum Foo {
    A,
    B,
}

impl PartialEq for Foo {
    fn eq(&self, other: &Self) -> bool {
        self == other // bad!
    }
}
```

Use instead:

```rust,no_run
#[derive(PartialEq)]
enum Foo {
    A,
    B,
}
```

As an alternative, rewrite the logic without recursion:

```rust,no_run
enum Foo {
    A,
    B,
}

impl PartialEq for Foo {
    fn eq(&self, other: &Self) -> bool {
        matches!((self, other), (Foo::A, Foo::A) | (Foo::B, Foo::B))
    }
}
```

Source: [`unconditional_recursion.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unconditional_recursion.rs#L20).
