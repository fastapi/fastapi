# Strict Content-Type Checking { #strict-content-type-checking }

By default, **FastAPI** parses a request body as JSON only when the `Content-Type` header indicates JSON, for example `application/json`.

/// warning | Pydantic's `Json` type

Avoid using Pydantic's `Json` type for request data.

For a JSON request body, declare the type you expect directly, for example `Item`. Don't wrap the body type in Pydantic's `Json[Item]`.

That type asks Pydantic to decode JSON from a string or bytes during validation. An endpoint declared this way can accept JSON sent as `text/plain` even with `strict_content_type=True`.

A browser can send a plain-text request across origins without a CORS preflight. The endpoint can change state even if the browser prevents the sending page from reading the response.

///

## CSRF Risk { #csrf-risk }

Strict content-type checking helps protect JSON endpoints against **cross-site request forgery (CSRF)** when an app runs on `localhost` or an internal network and trusts requests from that network without authentication.

## Example Attack { #example-attack }

Imagine you build a way to run a local AI agent.

It provides an API at

```
http://localhost:8000/v1/agents/multivac
```

There's also a frontend at

```
http://localhost:8000
```

/// tip

Note that both have the same host.

///

Then using the frontend you can make the AI agent do things on your behalf.

As it's running **locally**, and not in the open internet, you decide to **not have any authentication** set up, just trusting the access to the local network.

Then one of your users could install it and run it locally.

Then they could open a malicious website, e.g. something like

```
https://evilhackers.example.com
```

And that malicious website sends requests using `fetch()` with a `Blob` body to the local API at

```
http://localhost:8000/v1/agents/multivac
```

In this example, the request has no `Content-Type` header or other headers that would trigger a CORS preflight. The local API accepts requests without credentials because it trusts access from the local network.

Then the malicious website could make the local AI agent send angry messages to the user's ex-boss... or worse. 😅

## Open Internet { #open-internet }

If your app is in the open internet, you wouldn't "trust the network" and let anyone send privileged requests without authentication.

Attackers could simply run a script to send requests to your API, no need for browser interaction, so you are probably already securing any privileged endpoints.

The example above relies on the local network being the app's only protection.

## Allowing Requests Without Content-Type { #allowing-requests-without-content-type }

If you need to support clients that don't send a `Content-Type` header, you can disable strict checking by setting `strict_content_type=False`:

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

With this setting, requests without a `Content-Type` header will have their body parsed as JSON, which is the same behavior as older versions of FastAPI.

/// note

This behavior and configuration was added in FastAPI 0.132.0.

///
