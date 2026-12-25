# How `Cargo.lock` pins a Git dependency to one commit

Now our builds will be the same. But there’s a big drawback: now you have to
manually think about SHA-1s every time you want to update our library. This is
both tedious and error prone.

Enter the `Cargo.lock`. Because of its existence, you don’t need to manually
keep track of the exact revisions: Cargo will do it for you. When you have a
manifest like this:

```toml
[package]
name = "hello_world"
version = "0.1.0"

[dependencies]
regex = { git = "https://github.com/rust-lang/regex.git" }
```

Cargo will take the latest commit and write that information out into your
`Cargo.lock` when you build for the first time. That file will look like this:

```toml
[[package]]
name = "hello_world"
version = "0.1.0"
dependencies = [
 "regex 1.5.0 (git+https://github.com/rust-lang/regex.git#9f9f693768c584971a4d53bc3c586c33ed3a6831)",
]

[[package]]
name = "regex"
version = "1.5.0"
source = "git+https://github.com/rust-lang/regex.git#9f9f693768c584971a4d53bc3c586c33ed3a6831"
```

You can see that there’s a lot more information here, including the exact
revision you used to build. Now when you give your package to someone else,
they’ll use the exact same SHA, even though you didn’t specify it in your
`Cargo.toml`.

When you're ready to opt in to a new version of the library, Cargo can
re-calculate the dependencies and update things for you:

```console
$ cargo update         # updates all dependencies
$ cargo update regex   # updates just “regex”
```

This will write out a new `Cargo.lock` with the new version information. Note
that the argument to `cargo update` is actually a
[Package ID Specification](../cargo-reference/package-id-specifications.md) and `regex` is just a
short specification.

Source: [`cargo-toml-vs-cargo-lock`](https://doc.rust-lang.org/1.100.1/cargo/guide/cargo-toml-vs-cargo-lock.html).
