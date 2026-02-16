# Architecture Decisions

## 1) WebSocket with static HTML/JS frontend
- WebSocket gives real-time chat behavior and aligns with chat-style UX. (not necessary here, but for practice)
- Static HTML/JS keeps the codebase very small and removes frontend build complexity.

## 2) SQLite for persistence
- SQLite avoids running a separate database service.
- A single `messages` table with `AUTOINCREMENT` id ensures deterministic ordering.
- Docker volume stores DB file so messages survive container restarts.

## 3) History replay on connect
- On each WebSocket connection, server sends full ordered history first.
- This guarantees browser reopen restores state from server truth.

## 4) Minimal message contract
- Client sends only `{ text }`.
- Server emits `history` and `message` event types.
- Small protocol keeps implementation easy.

## 5) Deliberate tradeoffs
- Single-user local scope only (no auth, no multi-room, no pagination).
- Next production steps would be auth, input limits, and multi-client broadcast behavior.
