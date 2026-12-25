# `--target`: documenting for another platform

## `--target`: generate documentation for the specified target triple

Using this flag looks like this:

```bash
$ rustdoc src/lib.rs --target x86_64-pc-windows-gnu
```

Similar to the `--target` flag for `rustc`, this generates documentation
for a target triple that's different than your host triple.

All of the usual caveats of cross-compiling code apply.

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustdoc/command-line-arguments.html#--target-generate-documentation-for-the-specified-target-triple).
