# Using incremental compilation for `rustc` builds

You can further enable the `--incremental` flag to save additional time in subsequent rebuilds:

```bash
./x test tests/ui --incremental --test-args issue-1234
```

If you don't want to include the flag with every command, you can enable it in the `bootstrap.toml`:

```toml
[rust]
incremental = true
```

Note that incremental compilation will use more disk space than usual.
If disk space is a concern for you,
you might want to check the size of the `build` directory from time to time.

Source: [`suggested`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/suggested.md#using-incremental-compilation).
