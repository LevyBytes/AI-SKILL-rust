# Credential provider protocol: startup, hello message and registry information

## Credential Provider Protocol

This document describes information for building a Cargo credential provider. For information on
setting up or using a credential provider, see [Registry Authentication](choosing-credential-providers.md).

When using an external credential provider, Cargo communicates with the credential
provider using stdin/stdout messages passed as single lines of JSON.

Cargo will always execute the credential provider with the `--cargo-plugin` argument.
This enables a credential provider executable to have additional functionality beyond
what Cargo needs. Additional arguments are included in the JSON via the `args` field.

## JSON messages

The JSON messages in this document have newlines added for readability.
Actual messages must not contain newlines.

## Credential hello

* Sent by: credential provider
* Purpose: used to identify the supported protocols on process startup

```javascript
{
    "v":[1]
}
```

Requests sent by Cargo will include a `v` field set to one of the versions listed here.
If Cargo does not support any of the versions offered by the credential provider, it will issue an
error and shut down the credential process.

## Registry information

* Sent by: Cargo
Not a message by itself. Included in all messages sent by Cargo as the `registry` field.

```javascript
{
    // Index URL of the registry
    "index-url":"https://github.com/rust-lang/crates.io-index",
    // Name of the registry in configuration (optional)
    "name": "crates-io",
    // HTTP headers received from attempting to access an authenticated registry (optional)
    "headers": ["WWW-Authenticate: cargo"]
}
```

Source: [`credential-provider-protocol`](https://doc.rust-lang.org/1.100.1/cargo/reference/credential-provider-protocol.html).
