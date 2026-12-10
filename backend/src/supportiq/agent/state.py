"""Typed state that will flow through the LangGraph agent (Phase 4).

Defined now so every later phase agrees on the same shape.
"""

from __future__ import annotations

from typing import Any, Literal, TypedDict

Intent = Literal[
    "order_status",
    "refund_request",
    "cancellation_request",
    "policy_question",
    "complaint",
    "greeting",
    "unknown",
]


class ChatMessage(TypedDict):
    role: Literal["user", "assistant", "system", "tool"]
    content: str


class AgentState(TypedDict, total=False):
    tenant_id: str
    conversation_id: str
    messages: list[ChatMessage]
    intent: Intent
    risk_flags: list[str]
    verified_order_id: str | None
    retrieved_chunks: list[dict[str, Any]]
    tool_results: list[dict[str, Any]]
    pending_action: dict[str, Any] | None  # waits for customer confirmation
    needs_human: bool
    escalation_reason: str | None
    final_response: str | None
