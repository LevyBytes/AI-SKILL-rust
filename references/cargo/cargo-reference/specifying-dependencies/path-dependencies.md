# Specifying path dependencies

Over time, our `hello_world` package from [the guide](../../cargo-guide/INDEX.md) has
grown significantly in size! It’s gotten to the point that we probably want to
split out a separate crate for others to use. To do this Cargo supports **path
dependencies** which are typically sub-crates that live within one repository.
Let’s start by making a new crate inside of our `hello_world` package:

```console
# inside of hello_world/
$ cargo new hello_utils
```

This will create a new folder `hello_utils` inside of which a `Cargo.toml` and
`src` folder are ready to be configured. To tell Cargo about this, open
up `hello_world/Cargo.toml` and add `hello_utils` to your dependencies:

```toml
[dependencies]
hello_utils = { path = "hello_utils" }
```

This tells Cargo that we depend on a crate called `hello_utils` which is found
in the `hello_utils` folder, relative to the `Cargo.toml` file it’s written in.

The next `cargo build` will automatically build `hello_utils` and
all of its dependencies.

## No local path traversal

The local paths must point to the exact folder with the dependency's `Cargo.toml`.
Unlike with `git` dependencies, Cargo does not traverse local paths.
For example, if `regex-lite` and `regex-syntax` are members of a
locally cloned `rust-lang/regex` repo, they have to be referred to by the full path:

```toml
# git key accepts the repo root URL and Cargo traverses the tree to find the crate
[dependencies]
regex-lite   = { git = "https://github.com/rust-lang/regex.git" }
regex-syntax = { git = "https://github.com/rust-lang/regex.git" }

# path key requires the member name to be included in the local path
[dependencies]
regex-lite   = { path = "../regex/regex-lite" }
regex-syntax = { path = "../regex/regex-syntax" }
```

## Local paths in published crates

Crates that use dependencies specified with only a path are not
permitted on [crates.io](https://crates.io/).

If we wanted to publish our `hello_world` crate,
we would need to publish a version of `hello_utils` to [crates.io](https://crates.io/) as a separate crate
and specify its version in the dependencies line of `hello_world`:

```toml
[dependencies]
hello_utils = { path = "hello_utils", version = "0.1.0" }
```

The use of `path` and `version` keys together is explained in the [Multiple locations](version-key-with-git-or-path.md#multiple-locations) section.

> [!NOTE]
> [crates.io](https://crates.io/) does not allow packages to be published with
> dependencies on code outside of [crates.io](https://crates.io/), except for [dev-dependencies](development-dependencies.md).
> See the [Multiple locations](version-key-with-git-or-path.md#multiple-locations) section
> for a fallback alternative for `git` and `path` dependencies.

Source: [`specifying-dependencies`](https://doc.rust-lang.org/1.100.1/cargo/reference/specifying-dependencies.html#specifying-path-dependencies).
