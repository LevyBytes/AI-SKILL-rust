# `cargo help` command: synopsis, description and examples

## NAME

cargo-help --- Get help for a Cargo command

## SYNOPSIS

`cargo help` [_subcommand_]

## DESCRIPTION

Prints a help message for the given command.

For commands with subcommands, separate the command levels with spaces. For
example, `cargo help report future-incompatibilities` displays help for the
`cargo report future-incompatibilities` command.

Spaces separate hierarchy levels only between a parent command and its
subcommands. Dashes that are part of a command's name, such as
`generate-lockfile`, must always be preserved.

Multiple command levels can also be written as a single dash-joined word.
For example, `cargo help report-future-incompatibilities` is equivalent to
`cargo help report future-incompatibilities`.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Get help for a command:

   ```
   cargo help build
   ```

2. Get help for a nested command:

   ```
   cargo help report future-incompatibilities
   ```

3. The dash-joined form also works:

   ```
   cargo help report-future-incompatibilities
   ```

4. Help is also available with the `--help` flag:

   ```
   cargo build --help
   ```

## SEE ALSO

[cargo(1)](cargo-description.md)

Source: [`cargo-help`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-help.html).
