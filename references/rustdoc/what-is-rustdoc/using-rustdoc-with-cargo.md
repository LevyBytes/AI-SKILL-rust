# Using rustdoc with Cargo: `cargo doc`

Cargo also has integration with `rustdoc` to make it easier to generate
docs. Instead of the `rustdoc` command, we could have done this:

```bash
$ cargo doc
```

If you want `cargo` to automatically open the generated documentation, you can use:

```bash
$ cargo doc --open
```

Internally, `cargo doc` calls out to `rustdoc` like this:

```bash
$ rustdoc --crate-name docs src/lib.rs -o <path>/docs/target/doc -L
dependency=<path>/docs/target/debug/deps
```

You can see this with `cargo doc --verbose`.

It generates the correct `--crate-name` for us, as well as pointing to
`src/lib.rs`. But what about those other arguments?

 - `-o` controls the *o*utput of our docs. Instead of a top-level
 `doc` directory, notice that Cargo puts generated documentation under
 `target`. That is the idiomatic place for generated files in Cargo projects.
 - `-L` flag helps rustdoc find the dependencies your code relies on.
 If our project used dependencies, we would get documentation for them as well!

Source: [`what-is-rustdoc`](https://doc.rust-lang.org/1.100.1/rustdoc/what-is-rustdoc.html#using-rustdoc-with-cargo).
