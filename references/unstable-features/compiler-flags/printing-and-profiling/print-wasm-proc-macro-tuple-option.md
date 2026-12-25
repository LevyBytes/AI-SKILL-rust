# `--print=wasm-proc-macro-tuple` option

The tracking issue for this feature is: [#160389](https://github.com/rust-lang/rust/issues/160389).

------------------------

This option of the `--print` flag produces the target for which wasm proc-macros should be compiled.

Intended to be used like this:

```bash
rustc --print=wasm-proc-macro-tuple -Zunstable-options
```

Source: [`print-wasm-proc-macro-tuple`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/print-wasm-proc-macro-tuple.html).
