# `-Z json-target-spec`: custom target files for `--target`

* Tracking Issue: [rust-lang/rust#151528](https://github.com/rust-lang/rust/issues/151528)

The `-Z json-target-spec` CLI flag enables the ability to use [custom target spec JSON files](../../../../compiler/targets/custom-targets.md) as a target.

```console
cargo +nightly build --target my-target.json -Z json-target-spec
```

This usually must be combined with [build-std](build-std.md#build-std).

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#json-target-spec).
