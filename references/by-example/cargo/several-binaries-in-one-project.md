# Conventions: several binaries in `src/bin`

In the previous chapter, we saw the following directory hierarchy:

```txt
foo
├── Cargo.toml
└── src
    └── main.rs
```

Suppose that we wanted to have two binaries in the same project, though. What
then?

It turns out that `cargo` supports this. The default binary name is `main`, as
we saw before, but you can add additional binaries by placing them in a `bin/`
directory:

```txt
foo
├── Cargo.toml
└── src
    ├── main.rs
    └── bin
        └── my_other_bin.rs
```

To tell `cargo` to only compile or run this binary, we just pass `cargo` the
`--bin my_other_bin` flag, where `my_other_bin` is the name of the binary we
want to work with.

In addition to extra binaries, `cargo` supports [more features](../../cargo/cargo-guide/package-layout.md) such as
benchmarks, tests, and examples.

In the next chapter, we will look more closely at tests.

Source: [`conventions`](https://doc.rust-lang.org/1.100.1/rust-by-example/cargo/conventions.html).
