# MCP through a real architecture: research brief (2026-12-01, for Dec 28 post)
Question: How does one MCP request actually flow through host, client and server under the current spec, and where is the security boundary?
Second-level angle: The current revision (2026-07-28, stable release tagged 28 Jul 2026) made MCP stateless and removed the initialize handshake, sessions and server-initiated requests, so most explainers in circulation describe an older protocol. OAuth secures the client-to-server hop only; the real trust boundary is the host's decisions about which servers share a session and which calls need a human.

## Verified facts (fact · value · conditions · source)
- Current spec version: 2026-07-28. Schema dirs in repo: 2024-11-05, 2025-03-26, 2025-06-18, 2025-11-25, 2026-07-28, draft. Release tag 2026-07-28 published 2026-07-28; RC 2026-05-29 · github.com/modelcontextprotocol/modelcontextprotocol (gh api releases, contents/schema), checked 2026-12-01.
- "MCP is a stateless protocol: every request is self-contained and carries its own protocol version and capabilities" · architecture/index.mdx.
- Changelog major changes: removed protocol-level sessions and Mcp-Session-Id; removed initialize/notifications/initialized; version + client capabilities in _meta of every request; added server/discover (servers MUST implement); subscriptions/listen replaces GET endpoint and resources/subscribe; removed ping and logging/setLevel; tasks moved to an extension; Multi Round-Trip Requests (MRTR) replace server-initiated requests (roots/list, sampling/createMessage, elicitation/create); required resultType field; SSE resumability removed · changelog.mdx.
- Deprecated in 2026-07-28: Roots, Sampling, Logging (SEP-2577), Dynamic Client Registration (in favour of Client ID Metadata Documents); earliest removal = first revision on or after 2027-07-28 · deprecated.mdx.
- Roles: host creates/manages clients, enforces security policies and consent, coordinates LLM integration, aggregates context; each client talks to exactly one server; servers expose resources, tools, prompts. Design principle 3: "Servers should not be able to read the whole conversation, nor 'see into' other servers" · architecture/index.mdx.
- Control hierarchy: prompts user-controlled, resources application-controlled, tools model-controlled · server/index.mdx.
- stdio: client launches server as subprocess; newline-delimited JSON-RPC; server MUST NOT write requests to stdout · basic/transports/stdio.mdx. Authorization: STDIO implementations SHOULD NOT follow the auth spec and should retrieve credentials from the environment · basic/authorization/index.mdx.
- Streamable HTTP: single MCP endpoint accepting POST; every JSON-RPC message its own POST; reply is application/json or an SSE stream scoped to that request; servers MUST validate Origin (DNS rebinding); local servers SHOULD bind to 127.0.0.1; required headers Mcp-Method (all requests) and Mcp-Name (tools/call, resources/read, prompts/get) · basic/transports/streamable-http.mdx.
- server/discover result: supportedVersions, capabilities, serverInfo, instructions, ttlMs, cacheScope; serverInfo is self-reported and SHOULD NOT be used for security decisions · server/discover.mdx.
- MRTR: server returns resultType "input_required" with inputRequests and/or requestState; client retries with a different JSON-RPC id, inputResponses and the exact requestState; servers MUST treat requestState as attacker-controlled and integrity-protect it (HMAC or AEAD) if it influences authorization/resource access/business logic · basic/patterns/mrtr.mdx.
- Auth: optional; when used on HTTP, MCP server = OAuth 2.1 resource server; MUST implement RFC 9728 protected resource metadata; 401 with WWW-Authenticate resource_metadata; PKCE; clients MUST use RFC 8707 resource parameter with the server's canonical URI; servers MUST validate audience; MUST NOT pass through the client's token to upstream APIs · basic/authorization/index.mdx, security-considerations.mdx.
- Tools: "there SHOULD always be a human in the loop with the ability to deny tool invocations"; clients MUST consider tool annotations untrusted unless from trusted servers · server/tools.mdx.
- Spec index: "MCP itself cannot enforce these security principles at the protocol level" · specification/latest (index).
- TypeScript SDK: v2.4.0 released 2026-10-23; supports "legacy" (2024-10-07 to 2025-11-25, initialize) and "modern" (2026-07-28) eras; versionNegotiation mode absent/legacy is the default, 'auto' probes with server/discover and falls back · typescript-sdk docs/protocol-versions.md; examples/mrtr.

## Derived numbers
None.

## How it actually works (walkthrough used in the post)
1. Optional server/discover. 2. tools/list: descriptions and schemas go into the model context (server-authored text). 3. First HTTP call 401 → RFC 9728 metadata → OAuth 2.1 + PKCE with resource=server URI → audience-bound token. 4. Model chooses tool → host consent → POST tools/call with Mcp-Method/Mcp-Name headers and _meta. 5. Server needs input → InputRequiredResult with elicitation form + requestState → client asks user → retry with new id. 6. Server calls upstream with its own token. 7. Result returns to host → model context.

## Competing approaches + when each wins
- stdio: local tools, single user, credentials in env; no network auth surface but runs with user's local privileges.
- Streamable HTTP: remote/multi-tenant servers; needs OAuth, Origin checks; stateless revision allows plain load balancing.
- Gateway policy (on Mcp-Method/Mcp-Name headers) vs host policy vs in-server policy: gateway centralises enforcement; host is the only place that sees the full conversation and the combination of servers.

## Limitations / open disagreements
- Adoption lag: SDK default is still the legacy handshake, so many deployed servers and clients still speak 2025-11-25. The post flags this rather than claiming the ecosystem has moved.
- Sampling is deprecated, not removed; it still works via MRTR during the deprecation window.
- Prompt-injection via tool results is out of scope for the protocol (addressed in Dec 29 post).

## What a reader can try or inspect
- Check which era your client negotiates (getProtocolEra() in TS SDK v2).
- Read examples/mrtr in typescript-sdk for HMAC-protected requestState.
- Inventory which MCP servers share a session in your host.

## Sources (primary first)
- modelcontextprotocol.io/specification/2026-07-28 (index, architecture, changelog, deprecated, server/discover, basic/patterns/mrtr, basic/transports/*, basic/authorization/*, server/tools)
- github.com/modelcontextprotocol/modelcontextprotocol (releases, docs/specification/2026-07-28)
- github.com/modelcontextprotocol/typescript-sdk (docs/protocol-versions.md, examples/mrtr)
