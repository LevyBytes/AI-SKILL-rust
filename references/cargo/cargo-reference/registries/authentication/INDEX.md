# Registry authentication

- Open when setting `registry.global-credential-providers` so that tokens go to the operating system's store. [Registry authentication: recommended configuration of credential providers](choosing-credential-providers.md).
- Open when comparing the credential stores that ship with Cargo on each platform. [Built-in providers: `cargo:token`, `cargo:wincred`, `cargo:macos-keychain`, `cargo:libsecret` and `cargo:token-from-stdout`](built-in-providers.md).
- Open when installing an external provider and naming it for all registries or for one. [Credential plugins such as `cargo-credential-1password`](credential-plugins.md).
- Open when writing an executable that Cargo starts with `--cargo-plugin` and exchanges JSON lines with. [Credential provider protocol: startup, hello message and registry information](provider-protocol.md).
- Open when a provider must handle the JSON that Cargo sends for each operation. [Requests to a credential provider: login, read and publish](provider-requests.md).
- Open when a provider returns a token with its cache rule, or confirms that credentials were stored or erased. [Success responses of a credential provider: get, login and logout](provider-success-responses.md).
- Open when a provider reports `url-not-supported`, `not-found`, `operation-not-supported` or another error. [Failure responses of a credential provider](provider-failure-responses.md).
- Open when following one full exchange between Cargo and a credential provider, message by message. [Example communication to request a token for reading](example-token-request.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
