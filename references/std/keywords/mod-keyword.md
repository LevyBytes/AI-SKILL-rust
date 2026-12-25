# Keyword `mod`

Organize code into [modules](../../language/items/modules.md).

Use `mod` to create new [modules](../../language/items/modules.md) to encapsulate code, including other
modules:

```rust
mod foo {
    mod bar {
        type MyType = (u8, u8);
        fn baz() {}
    }
}
```

Like [`struct`](struct-keyword.md)s and [`enum`](enum-keyword.md)s, a module and its content are private by
default, inaccessible to code outside of the module.

To learn more about allowing access, see the documentation for the [`pub`](pub-keyword.md)
keyword.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1004).
