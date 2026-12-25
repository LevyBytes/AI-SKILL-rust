# Faster builds with CI-rustc: `download-rustc`

If you are not working on the compiler, you often don't need to build the compiler tree.
For example,
you can skip building the compiler and only build the `library` tree or the tools under `src/tools`.
To achieve that,
you have to enable this by setting the `download-rustc` option in your configuration.
This tells bootstrap to use the latest nightly compiler for `stage > 0` steps,
meaning it will have two precompiled compilers: stage0 compiler and `download-rustc` compiler
for `stage > 0` steps.
This way, it will never need to build the in-tree compiler.
As a result, your build time will be significantly reduced by not building the in-tree compiler.

Source: [`suggested`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/suggested.md#faster-builds-with-ci-rustc).
