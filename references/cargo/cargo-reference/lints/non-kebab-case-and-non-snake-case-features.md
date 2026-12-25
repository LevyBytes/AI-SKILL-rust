# `non_kebab_case_features` and `non_snake_case_features`: one style for feature names

## `non_kebab_case_features`

- Group: `restriction`
- Level: `allow`

### What it does

Detect feature names that are not kebab-case.

### Why restrict this?

Having multiple naming styles within a workspace can be confusing.

### Drawbacks

Users would expect that a feature tightly coupled to a dependency would match the dependency's name.

### Example

```toml
[features]
foo_bar = []
```

Should be written as:

```toml
[features]
foo-bar = []
```

## `non_snake_case_features`

- Group: `restriction`
- Level: `allow`

### What it does

Detect feature names that are not snake-case.

### Why restrict this?

Having multiple naming styles within a workspace can be confusing.

### Drawbacks

Users would expect that a feature tightly coupled to a dependency would match the dependency's name.

### Example

```toml
[features]
foo-bar = []
```

Should be written as:

```toml
[features]
foo_bar = []
```

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html#non_kebab_case_features).
