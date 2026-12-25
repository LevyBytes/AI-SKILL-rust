# Success responses of a credential provider: get, login and logout

## Get success response

* Sent by: credential provider
* Purpose: Gives the credential to Cargo

```javascript
{"Ok":{
    // Response kind: this was a get request
    "kind":"get",
    // Token to send to the registry
    "token":"...",
    // Cache control. Can be one of the following:
    // * "never": do not cache
    // * "session": cache for the current cargo session
    // * "expires": cache for the current cargo session until expiration
    "cache":"expires",
    // Unix timestamp (only for "cache": "expires")
    "expiration":1693942857,
    // Is the token operation independent?
    "operation_independent":true
}}
```

The `token` will be sent to the registry as the value of the `Authorization` HTTP header.

`operation_independent` indicates whether the token can be cached across different
operations (such as publishing or fetching). In general, this should be `true` unless
the provider wants to generate tokens that are scoped to specific operations.

## Login success response

* Sent by: credential provider
* Purpose: Indicates the login was successful

```javascript
{"Ok":{
    // Response kind: this was a login request
    "kind":"login"
}}
```

## Logout success response

* Sent by: credential provider
* Purpose: Indicates the logout was successful

```javascript
{"Ok":{
    // Response kind: this was a logout request
    "kind":"logout"
}}
```

Source: [`credential-provider-protocol`](https://doc.rust-lang.org/1.100.1/cargo/reference/credential-provider-protocol.html#get-success-response).
