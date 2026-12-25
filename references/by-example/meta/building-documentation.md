# Meta: Documentation built with `cargo doc`

## Meta

Some topics aren't exactly relevant to how your program runs but provide you
tooling or infrastructure support which just makes things better for
everyone. These topics include:

- Documentation: Generate library documentation for users via the included
  `rustdoc`.
- [Playground](playground.md): Integrate the Rust Playground in your documentation.

## Documentation

Use `cargo doc` to build documentation in `target/doc`, `cargo doc --open`
will automatically open it in your web browser.

Use `cargo test` to run all tests (including documentation tests), and `cargo test --doc` to only run documentation tests.

These commands will appropriately invoke `rustdoc` (and `rustc`) as required.

Source: [`meta`](https://doc.rust-lang.org/1.100.1/rust-by-example/meta.html), [`doc`](https://doc.rust-lang.org/1.100.1/rust-by-example/meta/doc.html).
