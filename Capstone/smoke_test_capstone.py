#!/usr/bin/env python3
"""Simple smoke tests for the Qurani.ai capstone project."""

from __future__ import annotations

import sys

import server


def assert_contains(name: str, value: str, expected: str) -> None:
    if expected not in value:
        raise AssertionError(
            f"{name} did not contain expected text: {expected!r}"
        )


def assert_not_contains(name: str, value: str, unexpected: str) -> None:
    if unexpected in value:
        raise AssertionError(
            f"{name} unexpectedly contained: {unexpected!r}"
        )


def run_test(name: str, func) -> bool:
    try:
        func()
        print(f"PASS: {name}")
        return True
    except Exception as exc:  # pragma: no cover - simple smoke runner
        print(f"FAIL: {name} -> {exc}")
        return False


def test_get_ayah() -> None:
    result = server.get_ayah("2:255")
    assert_contains("get_ayah", result, "Ayah 2:255")
    assert_not_contains("get_ayah", result, "Error ")


def test_get_surah_arabic() -> None:
    result = server.get_surah(1)
    assert_contains("get_surah", result, "Surah 1")
    assert_contains("get_surah", result, "الفاتحة")


def test_get_surah_english() -> None:
    result = server.get_surah(55, edition="en.sahih")
    assert_contains("get_surah english", result, "The Most Merciful")
    assert_not_contains("get_surah english", result, "Error ")


def test_get_surah_multilingual() -> None:
    result = server.get_surah_multilingual(55)
    assert_contains("get_surah_multilingual", result, "AR:")
    assert_contains("get_surah_multilingual", result, "EN:")
    assert_contains("get_surah_multilingual", result, "UR:")


def test_show_surah_by_number() -> None:
    result = server.show_surah("55")
    assert_contains("show_surah number", result, "Surah 55")


def test_show_surah_by_name() -> None:
    result = server.show_surah("rahman")
    assert_contains("show_surah name", result, "Surah 55")


def test_show_surah_by_arabic_name() -> None:
    result = server.show_surah("الرحمن")
    assert_contains("show_surah arabic", result, "Surah 55")


def test_list_surahs() -> None:
    result = server.list_surahs()
    assert_contains("list_surahs", result, "1: Al-Faatiha")
    assert_contains("list_surahs", result, "55: Ar-Rahmaan")
    assert_contains("list_surahs", result, "114: An-Naas")


def test_search_surah_names() -> None:
    result = server.search_surah_names("rah")
    assert_contains("search_surah_names", result, "55: Ar-Rahmaan")


def test_get_random_ayah() -> None:
    result = server.get_random_ayah()
    assert_contains("get_random_ayah", result, "Random Ayah")
    assert_not_contains("get_random_ayah", result, "Error ")


def test_get_juz() -> None:
    result = server.get_juz(1)
    assert_contains("get_juz", result, "Juz 1")
    assert_not_contains("get_juz", result, "Error ")


def main() -> int:
    tests = [
        ("get_ayah", test_get_ayah),
        ("get_surah_arabic", test_get_surah_arabic),
        ("get_surah_english", test_get_surah_english),
        ("get_surah_multilingual", test_get_surah_multilingual),
        ("show_surah_by_number", test_show_surah_by_number),
        ("show_surah_by_name", test_show_surah_by_name),
        ("show_surah_by_arabic_name", test_show_surah_by_arabic_name),
        ("list_surahs", test_list_surahs),
        ("search_surah_names", test_search_surah_names),
        ("get_random_ayah", test_get_random_ayah),
        ("get_juz", test_get_juz),
    ]

    results = [run_test(name, test) for name, test in tests]
    passed = sum(results)
    total = len(results)
    print(f"\nSummary: {passed}/{total} tests passed")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
