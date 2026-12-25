# Yank and unyank endpoints of a registry

## Yank

- Endpoint: `/api/v1/crates/{crate_name}/{version}/yank`
- Method: DELETE
- Authorization: Included
- Headers:
    - `Accept`: `application/json`
- Body: None

The yank endpoint will set the `yank` field of the given version of a crate to
`true` in the index.

A successful response includes the JSON object:

```javascript
{
    // Indicates the yank succeeded, always true.
    "ok": true,
}
```

## Unyank

- Endpoint: `/api/v1/crates/{crate_name}/{version}/unyank`
- Method: PUT
- Authorization: Included
- Headers:
    - `Accept`: `application/json`
- Body: None

The unyank endpoint will set the `yank` field of the given version of a crate
to `false` in the index.

A successful response includes the JSON object:

```javascript
{
    // Indicates the unyank succeeded, always true.
    "ok": true,
}
```

Source: [`registry-web-api`](https://doc.rust-lang.org/1.100.1/cargo/reference/registry-web-api.html#yank).
