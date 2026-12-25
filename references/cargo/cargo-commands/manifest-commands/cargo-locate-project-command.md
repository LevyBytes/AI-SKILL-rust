# `cargo locate-project` command with `--workspace` and `--message-format`

## NAME

cargo-locate-project --- Print a JSON representation of a Cargo.toml file's location

## SYNOPSIS

`cargo locate-project` [_options_]

## DESCRIPTION

This command will print a JSON object to stdout with the full path to the manifest. The
manifest is found by searching upward for a file named `Cargo.toml` starting from the current
working directory.

If the project happens to be a part of a workspace, the manifest of the project, rather than
the workspace root, is output. This can be overridden by the `--workspace` flag. The root
workspace is found by traversing further upward or by using the field `package.workspace` after
locating the manifest of a workspace member.

## OPTIONS

**`--workspace`**

Locate the `Cargo.toml` at the root of the workspace, as opposed to the current
workspace member.

### Display Options

**`--message-format` *fmt***

The representation in which to print the project location. Valid values:

- `json` (default): JSON object with the path under the key “root”.
- `plain`: Just the path.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Display the path to the manifest based on the current directory:

   ```
   cargo locate-project
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-metadata(1)](cargo-metadata-command.md)

Source: [`cargo-locate-project`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-locate-project.html).
