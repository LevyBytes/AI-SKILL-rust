# `cargo version` command and `cargo --version`

## NAME

cargo-version --- Show version information

## SYNOPSIS

`cargo version` [_options_]

## DESCRIPTION

Displays the version of Cargo.

## OPTIONS

**`-v`**, **`--verbose`**

Display additional version information.

## EXAMPLES

1. Display the version:

   ```
   cargo version
   ```

2. The version is also available via flags:

   ```
   cargo --version
   cargo -V
   ```

3. Display extra version information:

   ```
   cargo -Vv
   ```

## SEE ALSO

[cargo(1)](cargo-description.md)

Source: [`cargo-version`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-version.html).
