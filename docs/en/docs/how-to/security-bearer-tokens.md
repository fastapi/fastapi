# Bearer Tokens { #bearer-tokens }

`HTTPBearer` and `APIKeyHeader` are *security utilities*. They extract credentials from the request, but they don't validate them.

The flow has three steps:

1. **Extraction**: the security utility reads the credentials from the request.
2. **Authentication**: a dependency validates the credentials and identifies the user.
3. **Authorization**: the endpoint checks whether the user is allowed to perform the action.

## Extract a Bearer Token { #extract-a-bearer-token }

`HTTPBearer` reads the `Authorization` header and checks that the scheme is `Bearer` (case-insensitively). It gives you an `HTTPAuthorizationCredentials` object with `scheme` and `credentials` attributes.

If the header is missing, malformed, or doesn't use the `Bearer` scheme, `HTTPBearer` returns a `401 Unauthorized` response with a `WWW-Authenticate: Bearer` header by default. It doesn't know anything about the token itself.

{* ../../docs_src/security_bearer_tokens/tutorial001.py hl[8,11:15] *}

/// note

Before FastAPI version `0.122.0`, these errors returned `403 Forbidden` instead.

///

## Validate a Token { #validate-a-token }

To authenticate the request, add a dependency that validates the token and returns the current user:

{* ../../docs_src/security_bearer_tokens/tutorial002.py hl[16:26] *}

The dependency raises an `HTTPException` with a `401` status code and a `WWW-Authenticate: Bearer` header when the token is not valid.

## 401 vs 403 { #401-vs-403 }

Use `401 Unauthorized` when the client is not authenticated: the token is missing, malformed, expired, or invalid. Include a `WWW-Authenticate` header so that clients know which authentication scheme to use.

Use `403 Forbidden` when the client is authenticated but doesn't have permission to perform the action.

This example adds an admin-only endpoint to the previous app:

{* ../../docs_src/security_bearer_tokens/tutorial003.py hl[37:44] *}

In this example, an unknown token returns `401`, and an authenticated user who is not an admin returns `403`.

/// tip

If you need to restore the old behavior of returning `403` when the token is missing, you can override `make_not_authenticated_error` in your security class, see [Use Old 403 Authentication Error Status Codes](authentication-error-status-code.md).

///

## API Keys { #api-keys }

`HTTPBearer` uses the standard HTTP `Authorization` scheme. If your API uses a custom header for credentials, extract it with `APIKeyHeader` and validate it in a dependency the same way:

{* ../../docs_src/security_bearer_tokens/tutorial004.py hl[14:30] *}

Setting `auto_error=False` makes the dependency receive `None` when the header is missing, instead of `APIKeyHeader` raising an authentication error automatically. If the dependency raises a `401` error itself, it should include a `WWW-Authenticate` header. For `APIKeyHeader`, FastAPI uses `WWW-Authenticate: APIKey` by default (a custom challenge, as API key authentication is not standardized).

## Testing { #testing }

Use `TestClient` to send a header in the request and test the accepted, rejected, and missing-token paths:

{* ../../docs_src/security_bearer_tokens/test_tutorial002.py hl[8:19] *}

/// note

The tokens in these examples are fake and stored in an in-memory dictionary. They are only used to show the flow, they are not a production-ready authentication system.

///
