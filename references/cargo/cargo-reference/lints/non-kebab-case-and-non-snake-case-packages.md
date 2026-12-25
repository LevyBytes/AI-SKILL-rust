# `non_kebab_case_packages` and `non_snake_case_packages`: one style for package names

## `non_kebab_case_packages`

- Group: `restriction`
- Level: `allow`

### What it does

Detect package names that are not kebab-case.

### Why restrict this?

Having multiple naming styles within a workspace can be confusing.

### Drawbacks

Users have to mentally translate package names to namespaces in Rust.

### Example

```toml
[package]
name = "foo_bar"
```

Should be written as:

```toml
[package]
name = "foo-bar"
```

## `non_snake_case_packages`

- Group: `restriction`
- Level: `allow`

### What it does

Detect package names that are not snake-case.

### Why restrict this?

Having multiple naming styles within a workspace can be confusing.

### Drawbacks

Users have to mentally translate package names to namespaces in Rust.

### Example

```toml
[package]
name = "foo_bar"
```

Should be written as:

```toml
[package]
name = "foo-bar"
```

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html#non_kebab_case_packages).
