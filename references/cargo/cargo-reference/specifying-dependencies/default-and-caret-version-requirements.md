# Specifying dependencies from crates.io: version requirement syntax, default and caret requirements

## Specifying Dependencies

Your crates can depend on other libraries from [crates.io](https://crates.io/) or other
registries, `git` repositories, or subdirectories on your local file system.
You can also temporarily override the location of a dependency --- for example,
to be able to test out a bug fix in the dependency that you are working on
locally. You can have different dependencies for different platforms, and
dependencies that are only used during development. Let's take a look at how
to do each of these.

## Specifying dependencies from crates.io

Cargo is configured to look for dependencies on [crates.io](https://crates.io/) by default. Only
the name and a version string are required in this case. In [the cargo
guide](../../cargo-guide/INDEX.md), we specified a dependency on the `time` crate:

```toml
[dependencies]
time = "0.1.12"
```

The version string `"0.1.12"` is called a version requirement.
It specifies a range of versions that can be selected from when [resolving dependencies](overriding-dependencies/when-to-override.md).
In this case, `"0.1.12"` represents the version range `>=0.1.12, <0.2.0`.
An update is allowed if it is within that range.
In this case, if we ran `cargo update time`, cargo should
update us to version `0.1.13` if it is the latest `0.1.z` release, but would not
update us to `0.2.0`.

## Default requirements

**Default requirements** specify a minimum version with the ability to update to [SemVer](https://semver.org) compatible versions.
Versions are considered compatible if their left-most non-zero major/minor/patch component is the same.
This is different from [SemVer](https://semver.org) which considers all pre-1.0.0 packages to be incompatible.

`1.2.3` is an example of a default requirement.

```notrust
1.2.3  :=  >=1.2.3, <2.0.0
1.2    :=  >=1.2.0, <2.0.0
1      :=  >=1.0.0, <2.0.0
0.2.3  :=  >=0.2.3, <0.3.0
0.2    :=  >=0.2.0, <0.3.0
0.0.3  :=  >=0.0.3, <0.0.4
0.0    :=  >=0.0.0, <0.1.0
0      :=  >=0.0.0, <1.0.0
```

## Caret requirements

**Caret requirements** are the default version requirement strategy.
This version strategy allows [SemVer](https://semver.org) compatible updates.
They are specified as version requirements with a leading caret (`^`).

`^1.2.3` is an example of a caret requirement.

Leaving off the caret is a simplified equivalent syntax to using caret requirements.
While caret requirements are the default, it is recommended to use the
simplified syntax when possible.

`log = "^1.2.3"` is exactly equivalent to `log = "1.2.3"`.

Source: [`specifying-dependencies`](https://doc.rust-lang.org/1.100.1/cargo/reference/specifying-dependencies.html).
