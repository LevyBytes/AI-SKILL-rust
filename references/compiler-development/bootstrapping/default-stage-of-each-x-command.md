# Building the stages: the default stage of each `x` command

The script [`./x`](https://github.com/rust-lang/rust/blob/HEAD/x) tries to be helpful and pick the stage you most likely meant for each subcommand.
Here are some `x` commands with their default stages:

- `check`: `--stage 1`
- `clippy`: `--stage 1`
- `doc`: `--stage 1`
- `build`: `--stage 1`
- `test`: `--stage 1`
- `dist`: `--stage 2`
- `install`: `--stage 2`
- `bench`: `--stage 2`

You can always override the stage by passing `--stage N` explicitly.

For more information about stages, [see below](stage-flags-and-artifacts.md).

Source: [`what-bootstrapping-does`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/bootstrapping/what-bootstrapping-does.md#building-the-stages).
