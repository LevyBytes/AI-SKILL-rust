# Failure responses of a credential provider

## Failure response (URL not supported)

* Sent by: credential provider
* Purpose: Gives error information to Cargo

```javascript
{"Err":{
    "kind":"url-not-supported"
}}
```

Sent if the credential provider is designed
to only handle specific registry URLs and the given URL
is not supported. Cargo will attempt another provider if
available.

## Failure response (not found)

* Sent by: credential provider
* Purpose: Gives error information to Cargo

```javascript
{"Err":{
    // Error: The credential could not be found in the provider.
    "kind":"not-found"
}}
```

Sent if the credential could not be found. This is expected for
`get` requests where the credential is not available, or `logout`
requests where there is nothing found to erase.

## Failure response (operation not supported)

* Sent by: credential provider
* Purpose: Gives error information to Cargo

```javascript
{"Err":{
    // Error: The credential could not be found in the provider.
    "kind":"operation-not-supported"
}}
```

Sent if the credential provider does not support the requested operation.
If a provider only supports `get` and a `login` is requested, the
provider should respond with this error.

## Failure response (other)

* Sent by: credential provider
* Purpose: Gives error information to Cargo

```javascript
{"Err":{
    // Error: something else has failed
    "kind":"other",
    // Error message string to be displayed
    "message": "free form string error message",
    // Detailed cause chain for the error (optional)
    "caused-by": ["cause 1", "cause 2"]
}}
```

Source: [`credential-provider-protocol`](https://doc.rust-lang.org/1.100.1/cargo/reference/credential-provider-protocol.html#failure-response-url-not-supported).
