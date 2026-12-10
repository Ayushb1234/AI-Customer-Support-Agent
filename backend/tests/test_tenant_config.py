from __future__ import annotations

import pytest
from pydantic import ValidationError

from supportiq.core.config import get_settings
from supportiq.core.security import mask_phone, normalize_phone
from supportiq.tenants.schemas import TenantConfig, load_all_tenant_configs


def test_all_demo_tenant_configs_load():
    configs = load_all_tenant_configs(get_settings().tenant_config_dir)
    assert {"demo_store", "university_demo"} <= set(configs)


def test_two_tenants_share_schema_but_differ_in_tools():
    configs = load_all_tenant_configs(get_settings().tenant_config_dir)
    store, uni = configs["demo_store"], configs["university_demo"]
    assert store.vertical == "ecommerce" and uni.vertical == "education"
    assert "order_lookup" in store.tools
    assert "order_lookup" not in uni.tools


def test_ecommerce_tenant_has_refund_policy():
    store = load_all_tenant_configs(get_settings().tenant_config_dir)["demo_store"]
    assert store.policies is not None
    assert store.policies.refund.return_window_days == 7
    assert store.policies.refund.auto_refund_max_amount == 1000


def test_invalid_tenant_id_rejected():
    with pytest.raises(ValidationError):
        TenantConfig(tenant_id="Bad Tenant!", display_name="x", vertical="ecommerce")


def test_duplicate_tools_rejected():
    with pytest.raises(ValidationError):
        TenantConfig(
            tenant_id="shop_x",
            display_name="x",
            vertical="ecommerce",
            tools=["order_lookup", "order_lookup"],
        )


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("9876543210", "9876543210"),
        ("+91 98765-43210", "9876543210"),
        ("09876543210", "9876543210"),
        ("12345", ""),
        ("", ""),
        (None, ""),
    ],
)
def test_normalize_phone(raw, expected):
    assert normalize_phone(raw) == expected


def test_mask_phone_shows_last_four_only():
    assert mask_phone("9876543210") == "******3210"
