# `cargo report` command: synopsis, description and examples

## NAME

cargo-report --- Generate and display various kinds of reports

## SYNOPSIS

`cargo report` _type_ [_options_]

## DESCRIPTION

Displays a report of the given _type_ --- currently, only `future-incompat` is supported

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Display the available kinds of reports:

   ```
   cargo report --help
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-report-future-incompatibilities(1)](cargo-report-future-incompatibilities-description.md)

Source: [`cargo-report`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-report.html).
