# Dep-info files: the `.d` files beside build artifacts

Next to each compiled artifact is a file called a "dep info" file with a `.d`
suffix. This file is a Makefile-like syntax that indicates all of the file
dependencies required to rebuild the artifact. These are intended to be used
with external build systems so that they can detect if Cargo needs to be
re-executed. The paths in the file are absolute by default. See the
[`build.dep-info-basedir`](configuration/compiler-settings/build-dep-info-basedir.md) config option to use relative paths.

```Makefile
# Example dep-info file found in target/debug/foo.d
/path/to/myproj/target/debug/foo: /path/to/myproj/src/lib.rs /path/to/myproj/src/main.rs
```

Source: [`build-cache`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-cache.html#dep-info-files).
