# Network and registries: `[http]`, `[net]`, `[registries]`, `[registry]` and `[source]`

- Open when adding a private registry's index URL, token, credential provider or minimum publish age, or when choosing `sparse` or `git` for crates.io. [`[registries]`: named registries and crates.io's protocol](registries-table.md).
- Open when commands without `--registry` should use another registry, or when one provider list or publish age applies to all of them. [`[registry]`: default registry and global credential providers](registry-table.md).
- Open when asking where `cargo login` stores a registry token and how a token can be given as an environment variable instead. [Credentials: the `credentials.toml` file](credentials-file.md).
- Open when a provider command with arguments is used in `registry.global-credential-providers` or by several registries. [`[credential-alias]`: short names for credential providers](credential-alias.md).
- Open when looking up `replace-with`, `directory`, `local-registry` or a `git` source with its branch, tag or revision. [`[source]`: keys for replacing a package source](source-table.md).
- Open when setting `net.retry`, `net.offline` or `net.git-fetch-with-cli`, or when an SSH host key is reported as unknown. [`[net]`: retries, offline mode, the `git` executable and SSH known hosts](net.md).
- Open when downloads fail behind a corporate proxy or with a certificate error: `http.proxy`, `http.cainfo`, `http.proxy-cainfo`, `http.check-revoke` and `http.ssl-version`. [`[http]` table: proxy and TLS certificate keys](http-proxy-and-tls.md).
- Open when a slow or unusual connection aborts or must be traced: `http.timeout`, `http.low-speed-limit`, `http.multiplexing`, `http.debug` and `http.user-agent`. [`[http]` table: timeouts, multiplexing, debugging and user agent](http-timeouts-and-requests.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
