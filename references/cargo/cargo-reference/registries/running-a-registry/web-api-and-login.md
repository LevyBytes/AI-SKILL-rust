# Web API: authorization, error format and the login URL

## Web API

A registry may host a web API at the location defined in `config.json` to
support any of the actions listed below.

Cargo includes the `Authorization` header for requests that require
authentication. The header value is the API token. The server should respond
with a 403 response code if the token is not valid. Users are expected to
visit the registry's website to obtain a token, and Cargo can store the token
using the [`cargo login`](../../../cargo-commands/publishing-commands/cargo-login-command.md) command, or by passing the token on the
command-line.

Responses use a 2xx response code for success.
Errors should use an appropriate response code, such as 404.
Failure
responses should have a JSON object with the following structure:

```javascript
{
    // Array of errors to display to the user.
    "errors": [
        {
            // The error message as a string.
            "detail": "error message text"
        }
    ]
}
```

If the response has this structure Cargo will display the detailed message to the user, even if the response code is 200.
If the response code indicates an error and the content does not have this structure, Cargo will display to the user a
 message intended to help debugging the server error. A server returning an `errors` object allows a registry to provide a more
detailed or user-centric error message.

For backwards compatibility, servers should ignore any unexpected query
parameters or JSON fields. If a JSON field is missing, it should be assumed to
be null. The endpoints are versioned with the `v1` component of the path, and
Cargo is responsible for handling backwards compatibility fallbacks should any
be required in the future.

Cargo sets the `User-Agent` header for all requests to the Cargo version such
as `cargo/1.32.0 (8610973aa 2019-01-02)`. This may be modified by the user in
a configuration value. Added in 1.29.

Other headers vary by endpoint and are documented below.

## Login

- Endpoint: `/me`

The "login" endpoint is not an actual API request. It exists solely for the
[`cargo login`](../../../cargo-commands/publishing-commands/cargo-login-command.md) command to display a URL to instruct a user to visit in a web
browser to log in and retrieve an API token.

Source: [`registry-web-api`](https://doc.rust-lang.org/1.100.1/cargo/reference/registry-web-api.html).
