# `cargo add` command: synopsis, description and examples

## NAME

cargo-add --- Add dependencies to a Cargo.toml manifest file

## SYNOPSIS

`cargo add` [_options_] _crate_...\
`cargo add` [_options_] `--path` _path_\
`cargo add` [_options_] `--git` _url_ [_crate_...]

## DESCRIPTION

This command can add or modify dependencies.

The source for the dependency can be specified with:

* _crate_`@`_version_: Fetch from a registry with a version constraint of "_version_"
* `--path` _path_: Fetch from the specified _path_
* `--git` _url_: Pull from a git repo at _url_

If no source is specified, then a best effort will be made to select one, including:

* Existing dependencies in other tables (like `dev-dependencies`)
* Workspace members
* Latest release in the registry

When you add a package that is already present, the existing entry will be updated with the flags specified.

Upon successful invocation, the enabled (`+`) and disabled (`-`) [features](../../../cargo-reference/features/defining-features.md) of the specified
dependency will be listed in the command's output.

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Add `regex` as a dependency

   ```
   cargo add regex
   ```

2. Add `trybuild` as a dev-dependency

   ```
   cargo add --dev trybuild
   ```

3. Add an older version of `nom` as a dependency

   ```
   cargo add nom@5
   ```

4. Add support for serializing data structures to json with `derive`s

   ```
   cargo add serde serde_json -F serde/derive
   ```

5. Add `windows` as a platform specific dependency on `cfg(windows)`

   ```
   cargo add windows --target 'cfg(windows)'
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-remove(1)](../cargo-remove-command.md)

Source: [`cargo-add`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-add.html).
