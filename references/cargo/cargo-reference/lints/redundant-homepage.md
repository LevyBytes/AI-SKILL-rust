# `redundant_homepage`: `package.homepage` repeats another URL field

- Group: `style`
- Level: `warn`
- Minimal [`package.rust-version`](../the-manifest-format/rust-version/field-and-its-uses.md): `1.79.0`

## What it does

Checks if the value of `package.homepage` is already covered by another field.

See also [`package.homepage` reference documentation](../the-manifest-format/documentation-homepage-and-repository.md#the-homepage-field).

## Why is this bad?

When package browsers render each link, a redundant link adds visual noise.

## Example

```toml
[package]
name = "foo"
homepage = "https://github.com/rust-lang/cargo/"
repository = "https://github.com/rust-lang/cargo/"
```

Should be written as:

```toml
[package]
name = "foo"
repository = "https://github.com/rust-lang/cargo/"
```

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html#redundant_homepage).
