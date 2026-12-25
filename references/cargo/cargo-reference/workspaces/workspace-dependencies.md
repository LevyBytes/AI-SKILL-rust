# The `dependencies` table of a workspace: versions shared by all members

The `workspace.dependencies` table is where you define dependencies to be
inherited by members of a workspace.

Specifying a workspace dependency is similar to [package dependencies](../specifying-dependencies/default-and-caret-version-requirements.md) except:

- Dependencies from this table cannot be declared as `optional`
- [`features`](../features/defining-features.md) declared in this table are additive with the `features` from `[dependencies]`
- `default-features` declared on a package dependency overrides the value set
  here in Edition 2024 packages (requires Rust 1.99+). Before Rust 1.99, or in
  earlier editions, package-level `default-features = false` may be ignored or
  rejected unless the workspace dependency also disables default features.

You can then [inherit the workspace dependency as a package dependency](../specifying-dependencies/inheriting-from-a-workspace.md)

Example:

```toml
# [PROJECT_DIR]/Cargo.toml
[workspace]
members = ["bar"]

[workspace.dependencies]
cc = "1.0.73"
rand = "0.8.5"
regex = { version = "1.6.0", default-features = false, features = ["std"] }
serde = { version = "1.0.190", default-features = true }
```

```toml
# [PROJECT_DIR]/bar/Cargo.toml
[package]
name = "bar"
version = "0.2.0"
edition = "2024"

[dependencies]
regex = { workspace = true, features = ["unicode"] }
serde = { workspace = true, default-features = false }

[build-dependencies]
cc.workspace = true

[dev-dependencies]
rand.workspace = true
```

> **MSRV:** Requires 1.64+

Source: [`workspaces`](https://doc.rust-lang.org/1.100.1/cargo/reference/workspaces.html#the-dependencies-table).
