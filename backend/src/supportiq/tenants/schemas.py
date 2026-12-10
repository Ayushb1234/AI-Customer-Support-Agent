"""Tenant configuration schema (Layer B in the architecture).

Each business (tenant) is described by one YAML file in config/tenants/.
The universal agent engine reads this config instead of hard-coding rules.
"""

from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field, field_validator

Vertical = Literal["ecommerce", "education", "healthcare", "fintech"]


class AssistantConfig(BaseModel):
    name: str = "Support Assistant"
    language: str = "English"
    fallback_to_human: bool = True


class KnowledgeConfig(BaseModel):
    sources: list[str] = Field(default_factory=list)


class SafetyConfig(BaseModel):
    allow_unverified_private_data: bool = False
    escalate_unknown_queries: bool = True


class RefundPolicyConfig(BaseModel):
    """Machine-readable refund/return rules. Must match policies.md."""

    return_window_days: int = Field(ge=0)
    # Orders at or above this amount need a human; the agent may not auto-file them.
    auto_refund_max_amount: float = Field(gt=0)
    refundable_statuses: list[str]
    non_returnable_categories: list[str] = Field(default_factory=list)


class CancellationPolicyConfig(BaseModel):
    cancellable_statuses: list[str]


class EcommercePolicyConfig(BaseModel):
    currency: str = "INR"
    refund: RefundPolicyConfig
    cancellation: CancellationPolicyConfig


class TenantConfig(BaseModel):
    tenant_id: str = Field(pattern=r"^[a-z0-9_]{3,64}$")
    display_name: str
    vertical: Vertical
    assistant: AssistantConfig = Field(default_factory=AssistantConfig)
    knowledge: KnowledgeConfig = Field(default_factory=KnowledgeConfig)
    tools: list[str] = Field(default_factory=list)
    safety: SafetyConfig = Field(default_factory=SafetyConfig)
    widget_keys: list[str] = Field(default_factory=list)
    allowed_origins: list[str] = Field(default_factory=list)
    policies: EcommercePolicyConfig | None = None

    @field_validator("tools")
    @classmethod
    def _unique_tools(cls, tools: list[str]) -> list[str]:
        if len(tools) != len(set(tools)):
            raise ValueError("duplicate tool names in tenant config")
        return tools


def load_tenant_config(path: Path) -> TenantConfig:
    with path.open(encoding="utf-8") as fh:
        return TenantConfig.model_validate(yaml.safe_load(fh))


def load_all_tenant_configs(directory: Path) -> dict[str, TenantConfig]:
    configs: dict[str, TenantConfig] = {}
    for path in sorted(directory.glob("*.yaml")):
        cfg = load_tenant_config(path)
        if cfg.tenant_id in configs:
            raise ValueError(f"duplicate tenant_id {cfg.tenant_id!r} in {path}")
        configs[cfg.tenant_id] = cfg
    return configs
