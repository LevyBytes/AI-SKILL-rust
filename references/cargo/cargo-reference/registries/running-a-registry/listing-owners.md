# Owners: list endpoint of a registry

## Owners

Cargo does not have an inherent notion of users and owners, but it does
provide the `owner` command to assist managing who has authorization to
control a crate. It is up to the registry to decide exactly how users and
owners are handled. See the [publishing documentation](../../../cargo-guide/publishing-on-crates-io/yanking-versions-and-managing-owners.md#cargo-owner) for a description of
how [crates.io](https://crates.io/) handles owners via GitHub users and teams.

## Owners: List

- Endpoint: `/api/v1/crates/{crate_name}/owners`
- Method: GET
- Authorization: Included
- Headers:
    - `Accept`: `application/json`
- Body: None

The owners endpoint returns a list of owners of the crate.

A successful response includes the JSON object:

```javascript
{
    // Array of owners of the crate.
    "users": [
        {
            // Unique unsigned 32-bit integer of the owner.
            "id": 70,
            // The unique username of the owner.
            "login": "github:rust-lang:core",
            // Name of the owner.
            // This is optional and may be null.
            "name": "Core",
        }
    ]
}
```

Source: [`registry-web-api`](https://doc.rust-lang.org/1.100.1/cargo/reference/registry-web-api.html#owners).
