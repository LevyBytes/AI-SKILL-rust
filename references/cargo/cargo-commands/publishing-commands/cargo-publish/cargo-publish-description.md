# `cargo publish` command: synopsis, description and examples

## NAME

cargo-publish --- Upload a package to the registry

## SYNOPSIS

`cargo publish` [_options_]

## DESCRIPTION

This command will create a distributable, compressed `.crate` file with the
source code of the package in the current directory and upload it to a
registry. The default registry is <https://crates.io>. This performs the
following steps:

1. Performs a few checks, including:
   - Checks the `package.publish` key in the manifest for restrictions on
     which registries you are allowed to publish to.
2. Create a `.crate` file by following the steps in [cargo-package(1)](../cargo-package/cargo-package-description.md).
3. Upload the crate to the registry. The server will perform additional
   checks on the crate. 
4. The client will poll waiting for the package to appear in the index,
   and may timeout. In that case, you will need to check for completion
   manually. This timeout does not affect the upload.

This command requires you to be authenticated using [cargo-login(1)](../cargo-login-command.md)
or environment variables of the [`registry.token`](../../../cargo-reference/configuration/network-and-registries/registry-table.md#registrytoken)
and [`registries.<name>.token`](../../../cargo-reference/configuration/network-and-registries/registries-table.md#registriesnametoken) config fields.

See [the reference](../../../cargo-guide/publishing-on-crates-io/account-and-api-token.md) for more details about
packaging and publishing.

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Publish the current package:

   ```
   cargo publish
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-package(1)](../cargo-package/cargo-package-description.md), [cargo-login(1)](../cargo-login-command.md)

Source: [`cargo-publish`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-publish.html).
