# Publish: the endpoint that receives a new crate version

- Endpoint: `/api/v1/crates/new`
- Method: PUT
- Authorization: Included
- Headers:
    - `Content-Type`: `application/octet-stream`
    - `Accept`: `application/json`
- Body: Included (see below)

The publish endpoint is used to publish a new version of a crate. The server
should validate the crate, make it available for download, and add it to the
index.

It is not required for the index to be updated before the successful response is sent.
After a successful response, Cargo will poll the index for a short period of time to identify that the new crate has been added.
If the crate does not appear in the index after a short period of time, then Cargo will display a warning letting the user know that the new crate is not yet available.

The body of the data sent by Cargo is:

- 32-bit unsigned little-endian integer of the length of JSON data.
- Metadata of the package as a JSON object.
- 32-bit unsigned little-endian integer of the length of the `.crate` file.
- The `.crate` file.

The following is a commented example of the JSON object. Some notes of some
restrictions imposed by [crates.io](https://crates.io/) are included only to illustrate some
suggestions on types of validation that may be done, and should not be
considered as an exhaustive list of restrictions [crates.io](https://crates.io/) imposes.

The full example is in [publish-endpoint-example.js](../../../../../assets/cargo/publish-endpoint-example.js), 92 lines.

A successful response includes the JSON object:

```javascript
{
    // Optional object of warnings to display to the user.
    "warnings": {
        // Array of strings of categories that are invalid and ignored.
        "invalid_categories": [],
        // Array of strings of badge names that are invalid and ignored.
        "invalid_badges": [],
        // Array of strings of arbitrary warnings to display to the user.
        "other": []
    }
}
```

Source: [`registry-web-api`](https://doc.rust-lang.org/1.100.1/cargo/reference/registry-web-api.html#publish).
