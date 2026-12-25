# Search endpoint of a registry

- Endpoint: `/api/v1/crates`
- Method: GET
- Authorization: Not Included
- Headers:
    - `Accept`: `application/json`
- Body: None
- Query Parameters:
    - `q`: The search query string.
    - `per_page`: Number of results, default 10, max 100.

The search request will perform a search for crates, using criteria defined on
the server.

A successful response includes the JSON object:

```javascript
{
    // Array of results.
    "crates": [
        {
            // Name of the crate.
            "name": "rand",
            // The highest version available.
            "max_version": "0.6.1",
            // Textual description of the crate.
            "description": "Random number generators and other randomness functionality.\n",
        }
    ],
    "meta": {
        // Total number of results available on the server.
        "total": 119
    }
}
```

Source: [`registry-web-api`](https://doc.rust-lang.org/1.100.1/cargo/reference/registry-web-api.html#search).
