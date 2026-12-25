# Inheriting a dependency from a workspace with `workspace = true`

Dependencies can be inherited from a workspace by specifying the
dependency in the workspace's [`[workspace.dependencies]`](../workspaces/workspace-dependencies.md) table.
After that, add it to the `[dependencies]` table with `workspace = true`.

Along with the `workspace` key, dependencies can also include these keys:

- [`optional`](../features/optional-dependencies.md): Note that the `[workspace.dependencies]` table is not allowed to specify `optional`.
- [`features`](../features/defining-features.md): These are additive with the features declared in the `[workspace.dependencies]`
- [`default-features`](../features/dependency-features.md) (Edition 2024 packages, requires Rust 1.99+):
  Overrides the value set in `[workspace.dependencies]`.
  If neither the package nor the workspace specifies `default-features`, it defaults to `true`.
  Before Rust 1.99, or in earlier editions, package-level `default-features = false`
  may be ignored or rejected unless the workspace dependency also disables default features.

Other than `optional`, `features`, and `default-features`, inherited dependencies
cannot use any other dependency key (such as `version`).

Dependencies in the `[dependencies]`, `[dev-dependencies]`, `[build-dependencies]`, and
`[target."...".dependencies]` sections support the ability to reference the
`[workspace.dependencies]` definition of dependencies.

```toml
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
rand = { workspace = true, optional = true }
```

Source: [`specifying-dependencies`](https://doc.rust-lang.org/1.100.1/cargo/reference/specifying-dependencies.html#inheriting-a-dependency-from-a-workspace).
