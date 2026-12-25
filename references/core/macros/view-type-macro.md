# `view_type!` macro

```rust
macro_rules! view_type {
    ($($arg:tt)*) => { ... };
}
```

`core::view_type`. Nightly-only: `view_type_macro`.

Creates a view type.

```rust
#![feature(view_types, view_type_macro)]
struct Foo {
    bar: usize,
    baz: u32,
}

type FooBar = std::view::view_type!(Foo.{ bar });
```

Source: [`view.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/view.rs#L17).
