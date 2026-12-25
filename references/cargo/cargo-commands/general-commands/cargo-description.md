# `cargo` command: synopsis, description and examples

## NAME

cargo --- The Rust package manager

## SYNOPSIS

`cargo` [_options_] _command_ [_args_]\
`cargo` [_options_] `--version`\
`cargo` [_options_] `--list`\
`cargo` [_options_] `--help`\
`cargo` [_options_] `--explain` _code_

## DESCRIPTION

This program is a package manager and build tool for the Rust language,
available at <https://rust-lang.org>.

_command_ may be one of:

- built-in commands, see below
- [aliases](../../cargo-reference/configuration/alias.md)
- [external tools](../../cargo-reference/external-tools/custom-subcommands.md)

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Build a local package and all of its dependencies:

   ```
   cargo build
   ```

2. Build a package with optimizations:

   ```
   cargo build --release
   ```

3. Run tests for a cross-compiled target:

   ```
   cargo test --target i686-unknown-linux-gnu
   ```

4. Create a new package that builds an executable:

   ```
   cargo new foobar
   ```

5. Create a package in the current directory:

   ```
   mkdir foo && cd foo
   cargo init .
   ```

6. Learn about a command's options and usage:

   ```
   cargo help clean
   ```

## BUGS

See <https://github.com/rust-lang/cargo/issues> for issues.

## SEE ALSO

[rustc(1)](../../../compiler/what-is-rustc.md), [rustdoc(1)](../../../rustdoc/what-is-rustdoc/first-run-on-a-crate.md)

Source: [`cargo`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo.html).
