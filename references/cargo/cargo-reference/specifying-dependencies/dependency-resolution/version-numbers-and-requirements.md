# Version numbers and version requirements: the highest version that matches

## Version numbers

Generally, Cargo prefers the highest version currently available.

For example, if you had a package in the resolve graph with:

```toml
[dependencies]
bitflags = "*"
```

If at the time the `Cargo.lock` file is generated, the greatest version of
`bitflags` is `1.2.1`, then the package will use `1.2.1`.

For an example of a possible exception, see [Rust version](rust-version.md).

## Version requirements

Package specify what versions they support, rejecting all others, through
[version requirements](../default-and-caret-version-requirements.md).

For example, if you had a package in the resolve graph with:

```toml
[dependencies]
bitflags = "1.0"  # meaning `>=1.0.0,<2.0.0`
```

If at the time the `Cargo.lock` file is generated, the greatest version of
`bitflags` is `1.2.1`, then the package will use `1.2.1` because it is the
greatest within the compatibility range. If `2.0.0` is published, it will
still use `1.2.1` because `2.0.0` is considered incompatible.

Source: [`resolver`](https://doc.rust-lang.org/1.100.1/cargo/reference/resolver.html#version-numbers).
