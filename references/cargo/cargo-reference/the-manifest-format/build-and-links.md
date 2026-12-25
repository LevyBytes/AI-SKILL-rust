# The `build` and `links` fields

## The `build` field

The `build` field specifies a file in the package root which is a [build
script](../build-scripts/overview-and-life-cycle.md) for building native code. More information can be found in the [build
script guide](../build-scripts/overview-and-life-cycle.md).

```toml
[package]
# ...
build = "build.rs"
```

The default is `"build.rs"`, which loads the script from a file named
`build.rs` in the root of the package. Use `build = "custom_build_name.rs"` to
specify a path to a different file or `build = false` to disable automatic
detection of the build script.

## The `links` field

The `links` field specifies the name of a native library that is being linked
to. More information can be found in the [`links`](../build-scripts/links-key-and-metadata.md) section of the build
script guide.

For example, a crate that links a native library called "git2" (e.g. `libgit2.a`
on Linux) may specify:

```toml
[package]
# ...
links = "git2"
```

Source: [`manifest`](https://doc.rust-lang.org/1.100.1/cargo/reference/manifest.html#the-build-field).
