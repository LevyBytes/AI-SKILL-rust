# `cargo clean` command with `--package`, `--workspace`, `--dry-run`, `--doc`, `--release`, `--profile` and `--target`

## NAME

cargo-clean --- Remove generated artifacts

## SYNOPSIS

`cargo clean` [_options_]

## DESCRIPTION

Remove artifacts from the target directory that Cargo has generated in the
past.

With no options, `cargo clean` will delete the entire target directory.

## Package Selection

When no packages are selected, all packages and all dependencies in the
workspace are cleaned.

**`-p` *spec*…**, **`--package` *spec*…**

Clean only the specified packages. This flag may be specified
multiple times. See [cargo-pkgid(1)](../manifest-commands/cargo-pkgid-command.md) for the SPEC format.

**`--workspace`**

Clean artifacts of the workspace members.

## Clean Options

**`--dry-run`**

Displays a summary of what would be deleted without deleting anything.
Use with `--verbose` to display the actual files that would be deleted.

**`--doc`**

This option will cause `cargo clean` to remove only the `doc` directory in
the target directory.

**`--release`**

Remove artifacts only in the `release` directory.

**`--profile` *name***

Remove artifacts only in the directory with the given profile name.

**`--target` *tuple***

Clean for the specified target architecture. Flag may be specified multiple times. The default is the host architecture. The general format of the tuple is
`<arch><sub>-<vendor>-<sys>-<abi>`.

Possible values:

- Any supported target in `rustc --print target-list`.
- `"host-tuple"`, which will internally be substituted by the host’s target. This can be particularly useful if you’re cross-compiling some crates, and don’t want to specify your host’s machine as a target (for instance, an `xtask` in a shared project that may be worked on by many hosts).
- A path to a custom target specification. See [Custom Target Lookup Path](../../../compiler/targets/custom-targets.md#custom-target-lookup-path) for more information.

This may also be specified with the `build.target` [config value](../../cargo-reference/configuration/config-files-and-precedence.md).

Note that specifying this flag makes Cargo run in a different mode where the
target artifacts are placed in a separate directory. See the
[build cache](../../cargo-reference/build-cache.md) documentation for more details.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Remove the entire target directory:

   ```
   cargo clean
   ```

2. Remove only the release artifacts:

   ```
   cargo clean --release
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-build(1)](cargo-build/cargo-build-description.md)

Source: [`cargo-clean`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-clean.html).
