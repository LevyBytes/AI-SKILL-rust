# `cargo search` command with `--limit`

## NAME

cargo-search --- Search packages in the registry. Default registry is crates.io

## SYNOPSIS

`cargo search` [_options_] [_query_...]

## DESCRIPTION

This performs a textual search for crates on <https://crates.io>. The matching
crates will be displayed along with their description in TOML format suitable
for copying into a `Cargo.toml` manifest.

## OPTIONS

### Search Options

**`--limit` *limit***

Limit the number of results (default: 10, max: 100).

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Search for a package from crates.io:

   ```
   cargo search serde
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-install(1)](cargo-install-description.md), [cargo-publish(1)](../publishing-commands/cargo-publish/cargo-publish-description.md)

Source: [`cargo-search`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-search.html).
