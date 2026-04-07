#!/usr/bin/env python3
"""Lightweight checks for the local Quran MCP server code."""

from __future__ import annotations

import sys

import quran_mcp_server as server


def assert_contains(name: str, value: str, expected: str) -> None:
    if expected not in value:
        raise AssertionError(f"{name} missing expected text: {expected!r}")


def run_test(name: str, func) -> bool:
    try:
        func()
        print(f"PASS: {name}")
        return True
    except Exception as exc:
        print(f"FAIL: {name} -> {exc}")
        return False


def test_search_quran() -> None:
    result = server.search_quran("patience")
    assert_contains("search_quran", result, "Search results for 'patience'")


def test_get_ayah() -> None:
    result = server.get_ayah("1:1")
    assert_contains("get_ayah", result, "Ayah 1:1")


def test_show_surah() -> None:
    result = server.show_surah("mulk")
    assert_contains("show_surah", result, "Surah 67")


def main() -> int:
    tests = [
        ("search_quran", test_search_quran),
        ("get_ayah", test_get_ayah),
        ("show_surah", test_show_surah),
    ]
    results = [run_test(name, func) for name, func in tests]
    passed = sum(results)
    total = len(results)
    print(f"\nSummary: {passed}/{total} tests passed")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
