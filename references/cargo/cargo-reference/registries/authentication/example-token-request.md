# Example communication to request a token for reading

1. Cargo spawns the credential process, capturing stdin and stdout.
2. Credential process sends the Hello message to Cargo
    ```javascript
    { "v": [1] }
   ```
3. Cargo sends the CredentialRequest message to the credential process (newlines added for readability).
    ```javascript
    {
        "v": 1,
        "kind": "get",
        "operation": "read",
        "registry":{"index-url":"sparse+https://registry-url/index/"}
    }
    ```
4. Credential process sends the CredentialResponse to Cargo (newlines added for readability).
    ```javascript
    {
        "token": "...",
        "cache": "session",
        "operation_independent": true
    }
    ```
5. Cargo closes the stdin pipe to the credential provider and it exits.
6. Cargo uses the token for the remainder of the session (until Cargo exits) when interacting with this registry.

Source: [`credential-provider-protocol`](https://doc.rust-lang.org/1.100.1/cargo/reference/credential-provider-protocol.html#example-communication-to-request-a-token-for-reading).
