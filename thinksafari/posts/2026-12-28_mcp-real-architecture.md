# Dec 28 (Mon) · 11:00 IST · Under the Hood · Architecture walkthrough

## POST

Most MCP diagrams still show an initialize handshake, a session ID and servers sending their own requests back to the client.

The current spec removed all three.

Revision 2026-07-28 made MCP stateless: every request carries its own protocol version and client capabilities. Sampling (servers asking your model to generate) is deprecated.

The roles stay. The host is your app: it owns the model, the conversation and the consent UI, and runs one client per server. Servers expose tools (the model picks them), resources (the app attaches them) and prompts (the user invokes them). By design, a server never sees the full conversation or other servers.

Two transports: stdio (a local subprocess, credentials from the environment) and Streamable HTTP (one endpoint, every message its own POST).

One request, end to end: a user in an IDE says "file a bug for this stack trace", with a remote issue-tracker server.

1. Discover. server/discover returns versions, capabilities and a cache lifetime.

2. List. tools/list returns tool names, descriptions and schemas, which the host pastes into the model's context. Text written by the server, inside your prompt.

3. Authorise. A 401 points the client to the server's auth metadata. It runs OAuth 2.1 with PKCE and binds the token to this one server (RFC 8707), so it is useless anywhere else.

4. Call. The model picks create_issue. The host asks the user to approve. The POST has Mcp-Method and Mcp-Name headers, so a gateway can apply policy without parsing the body.

5. Ask. The server needs a priority. It replies "input_required" with a form and an opaque requestState. The client asks the user and retries with a new request ID. The spec says servers must treat requestState as attacker-controlled and tamper-proof it.

6. Upstream. The server calls the tracker's API with its own token. Passing the client's token through is forbidden.

So where is the security boundary? OAuth answers one question: may this client call this server? It says nothing about what the server's text does once it is inside the model's context. The spec is blunt: tool annotations are untrusted unless the server is trusted, and MCP "cannot enforce these security principles at the protocol level".

The boundary is the host: which servers share a session, which tools the model sees, and which calls need a human.

Stateless pays off in ops: any server instance can answer any request. No sticky sessions. The cost: cross-call state becomes explicit handles in tool arguments.

One check: the official TypeScript SDK v2 speaks both eras, but its client defaults to the old handshake unless you enable version negotiation.

If you run MCP in production, where does policy live: the host, a gateway, or each server?

#MCP #AIAgents #AIEngineering

## FIRST COMMENT

Sources:
• MCP spec 2026-07-28 (stateless, server/discover, Streamable HTTP, auth): modelcontextprotocol.io/specification/2026-07-28
• Changelog 2026-07-28 (sessions and initialize removed, MRTR, deprecations): modelcontextprotocol.io/specification/2026-07-28/changelog
• Multi Round-Trip Requests, requestState rules: modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
• Authorization (OAuth 2.1, RFC 9728, RFC 8707, no token passthrough): modelcontextprotocol.io/specification/2026-07-28/basic/authorization
• Spec repo + release tags: github.com/modelcontextprotocol/modelcontextprotocol
• TypeScript SDK protocol versions (legacy is the default client mode): github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/protocol-versions.md

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | Each step checked against the 2026-07-28 spec text and SDK docs; simplified (discover is optional, headers exist only on HTTP) |
| Depth of insight | 19/20 | Current-spec walkthrough most readers have not seen; locates the boundary in the host, not in OAuth |
| Practical usefulness | 17/20 | Gives a version check, a policy question and the scaling trade-off; no code |
| Clarity | 14/15 | Roles, transports, six numbered steps, one boundary claim |
| Research quality | 9/10 | Spec, changelog, auth spec, official SDK docs (all primary) |
| Writing & presentation | 7/10 | Dense, close to the upper length bound |
| **Total** | **90** | Passes (≥88) |
