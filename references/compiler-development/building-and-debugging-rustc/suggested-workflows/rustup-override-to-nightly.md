# Configuring `rustup` to use nightly in the compiler tree

Some parts of the bootstrap process uses pinned, nightly versions of tools like rustfmt.
To make things like `cargo fmt` work correctly in your repo,
[install a nightly toolchain](https://rust-lang.github.io/rustup/concepts/channels.html?highlight=nightl#working-with-nightly-rust) with rustup, then run this command:

```console
cd <path to rustc repo>
rustup override set nightly
```

Don't forget to do this for all directories you have [setup a worktree for](git-worktrees-for-several-branches.md).
You may need to use the pinned nightly version from `src/stage0`,
but often the normal `nightly` channel will work.

**Note** see [the section on vscode](rust-analyzer-for-rustc.md) for how to configure it with this real rustfmt `x` uses,
and [the section on rustup](../how-to-build-and-run-the-compiler/creating-a-rustup-toolchain.md) for how to setup `rustup` toolchain for your bootstrapped compiler

**Note** This does _not_ allow you to build `rustc` with cargo directly.
You still have to use `x` to work on the compiler or standard library,
this just lets you use `cargo fmt`.

Source: [`suggested`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/suggested.md#configuring-rustup-to-use-nightly).
