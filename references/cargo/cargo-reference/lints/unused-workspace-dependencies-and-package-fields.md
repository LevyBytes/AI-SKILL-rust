# `unused_workspace_dependencies` and `unused_workspace_package_fields`: entries no member inherits

## `unused_workspace_dependencies`

- Group: `suspicious`
- Level: `warn`
- Minimal [`package.rust-version`](../the-manifest-format/rust-version/field-and-its-uses.md): `1.79.0`

### What it does

Checks for any entry in `[workspace.dependencies]` that has not been inherited

### Why is this bad?

They can give the false impression that these dependencies are used

### Example

```toml
[workspace.dependencies]
regex = "1"

[dependencies]
```

## `unused_workspace_package_fields`

- Group: `suspicious`
- Level: `warn`
- Minimal [`package.rust-version`](../the-manifest-format/rust-version/field-and-its-uses.md): `1.79.0`

### What it does

Checks for any fields in `[workspace.package]` that has not been inherited

### Why is this bad?

They can give the false impression that these fields are used

### Example

```toml
[workspace.package]
edition = "2024"

[package]
name = "foo"
```

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html#unused_workspace_dependencies).
