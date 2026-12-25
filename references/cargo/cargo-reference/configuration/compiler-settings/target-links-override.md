# `target.<tuple>.<links>`: values that replace a build script

The links sub-table provides a way to [override a build script](../../build-scripts/overriding-build-scripts.md). When
specified, the build script for the given `links` library will not be
run, and the given values will be used instead.

```toml
[target.x86_64-unknown-linux-gnu.foo]
rustc-link-lib = ["foo"]
rustc-link-search = ["/path/to/foo"]
rustc-flags = "-L /some/path"
rustc-cfg = ['key="value"']
rustc-env = {key = "value"}
rustc-cdylib-link-arg = ["…"]
metadata_key1 = "value"
metadata_key2 = "value"
```

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#targettuplelinks).
