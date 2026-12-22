"""Provide the test runner for printtostderr."""

__all__: list[str] = ["test"]

import unittest


def test() -> unittest.TextTestResult:
    """This function runs all the tests."""
    loader: unittest.TestLoader
    suite: unittest.TestSuite
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir="printtostderr.tests")
    return unittest.TextTestRunner().run(suite)
