# Configuring `rust-analyzer` for `rustc`: check commands and build directory

## Checking the "library" tree

Checking the "library" tree requires a stage1 compiler, which can be a heavy process on some computers.
For this reason, bootstrap has a flag called `--skip-std-check-if-no-download-rustc` that skips checking the
"library" tree if `rust.download-rustc` isn't available.
If you want to avoid putting a heavy load on your computer with `rust-analyzer`,
you can add the `--skip-std-check-if-no-download-rustc` flag to your `./x check` command in
the `rust-analyzer` configuration.

## Project-local rust-analyzer setup

`rust-analyzer` can help you check and format your code whenever you save a file.
By default, `rust-analyzer` runs the `cargo check` and `rustfmt` commands,
but you can override these commands to use more adapted versions of these tools
when hacking on `rustc`.
With custom setup, `rust-analyzer` can use `./x check` to check the sources,
and the stage 0 rustfmt to format them.

The default `rust-analyzer.check.overrideCommand` command line will check all
the crates and tools in the repository.
If you are working on a specific part,
you can override the command to only check the part you are working on to save checking time.
For example, if you are working on the compiler,
you can override the command to `x check compiler --json-output` to only check the compiler part.
You can run `x check --help --verbose` to see the available parts.

Running `./x setup editor` will prompt you to create a project-local LSP config
file for one of the supported editors.
You can also create the config file as a step of running `./x setup`.

## Using a shared build directory for rust-analyzer

By default, when rust-analyzer runs a bootstrap command,
it will use a separate build directory from manual command-line builds.
You can override this your generated LSP config file if you want to save disk space.

However, this is not recommended:

- Each build will lock the build directory and force the other to wait,
  so it becomes impossible to run command-line builds while rust-analyzer is running
  commands in the background.
- There is an increased risk of one of the builds deleting previously-built
  artifacts due to conflicting compiler flags or other settings,
  forcing additional rebuilds in some cases.

Source: [`suggested`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/suggested.md#checking-the-library-tree).
