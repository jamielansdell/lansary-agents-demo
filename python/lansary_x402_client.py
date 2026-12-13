#!/usr/bin/env python3
"""
Minimal Lansary REST client with x402 payment handling.
Requires: requests, eth-account (or similar for signing), and a funded Base wallet with USDC.

This is a demo. In production use official x402 client libraries or CDP tools.
Free endpoints are exercised here; the paid flow stops at the 402 challenge. For card payment use an API key instead (see ../README.md).
"""

import requests
import json
from typing import Optional

BASE = "https://mcp.lansary.com/agent/v1"

def free_search(query: str, limit: int = 5) -> dict:
    r = requests.get(f"{BASE}/search", params={"q": query, "limit": limit}, timeout=30)
    r.raise_for_status()
    return r.json()

def free_coverage() -> dict:
    r = requests.get(f"{BASE}/coverage", timeout=30)
    r.raise_for_status()
    return r.json()

def paid_synthesis(reference_token: str, wallet_private_key: Optional[str] = None) -> dict:
    """
    Call paid synthesis endpoint. Handles 402 by signing USDC transfer if key provided.
    Demo only — full x402 implementation requires EIP-3009 signing and facilitator verification.
    """
    url = f"{BASE}/company/ref/{reference_token}/synthesis"
    r = requests.get(url, timeout=30)
    if r.status_code == 402:
        print("402 Payment Required. x402 challenge received.")
        print(r.headers.get("PAYMENT-REQUIRED") or r.text[:500])
        if not wallet_private_key:
            raise RuntimeError("Payment required. Provide Base USDC wallet private key for demo payment.")
        raise NotImplementedError("Full x402 signing not implemented in this demo. Use CDP or x402 client libs.")
    r.raise_for_status()
    return r.json()

if __name__ == "__main__":
    print("=== Free coverage ===")
    cov = free_coverage()
    print(f"Company synthesis rows (exact): {cov.get('exact_inventory_snapshot', {}).get('counts', {}).get('lansary_company_synthesis')}")

    print("\n=== Free search: BAE Systems ===")
    results = free_search("BAE Systems", limit=2)
    print(json.dumps(results.get("results", [])[:1], indent=2))
