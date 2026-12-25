# Creating the Second Package in the Workspace: Adding a second package to a workspace

Next, let’s create another member package in the workspace and call it
`add_one`. Generate a new library crate named `add_one`:

```console
$ cargo new add_one --lib
     Created library `add_one` package
      Adding `add_one` as member of workspace at `file:///projects/add`
```

The top-level _Cargo.toml_ will now include the _add_one_ path in the `members`
list:

Filename: Cargo.toml

```toml
[workspace]
resolver = "3"
members = ["adder", "add_one"]
```

Your _add_ directory should now have these directories and files:

```text
├── Cargo.lock
├── Cargo.toml
├── add_one
│   ├── Cargo.toml
│   └── src
│       └── lib.rs
├── adder
│   ├── Cargo.toml
│   └── src
│       └── main.rs
└── target
```

In the _add_one/src/lib.rs_ file, let’s add an `add_one` function:

Filename: add_one/src/lib.rs

```rust,noplayground
pub fn add_one(x: i32) -> i32 {
    x + 1
}
```

Now we can have the `adder` package with our binary depend on the `add_one`
package that has our library. First, we’ll need to add a path dependency on
`add_one` to _adder/Cargo.toml_.

Source: [`ch14-03`](https://doc.rust-lang.org/1.100.1/book/ch14-03-cargo-workspaces.html#creating-the-second-package-in-the-workspace).
