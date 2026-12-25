# No more `mod.rs`

In Rust 2015, if you have a submodule:

```rust,ignore
// This `mod` declaration looks for the `foo` module in
// `foo.rs` or `foo/mod.rs`.
mod foo;
```

It can live in `foo.rs` or `foo/mod.rs`. If it has submodules of its own, it
*must* be `foo/mod.rs`. So a `bar` submodule of `foo` would live at
`foo/bar.rs`.

In Rust 2018 the restriction that a module with submodules must be named
`mod.rs` is lifted. `foo.rs` can just be `foo.rs`,
and the submodule is still `foo/bar.rs`. This eliminates the special
name, and if you have a bunch of files open in your editor, you can clearly
see their names, instead of having a bunch of tabs named `mod.rs`.

Rust 2015:

```text
.
├── lib.rs
└── foo/
    ├── mod.rs
    └── bar.rs
```

Rust 2018:

```text
.
├── lib.rs
├── foo.rs
└── foo/
    └── bar.rs
```

Source: [`path-changes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2018/path-changes.html#no-more-modrs).
