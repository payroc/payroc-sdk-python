"""
Global fixtures for integration tests.

This module provides shared fixtures for integration tests that run against
the Payroc UAT environment. API keys and terminal IDs are loaded from
environment variables.

NOTE: This file is in tests/integration which is fern-ignored and will not
be overwritten during SDK generation.
"""

import os
import pytest
from payroc import Payroc, PayrocEnvironment


def get_env(name: str, fallback_name: str = None) -> str:
    """
    Get an environment variable or raise an error if not set.
    
    Args:
        name: The name of the environment variable
        fallback_name: Optional fallback environment variable name
        
    Returns:
        The value of the environment variable
        
    Raises:
        ValueError: If the environment variable is not set
    """
    value = os.environ.get(name)
    if not value and fallback_name:
        value = os.environ.get(fallback_name)
    if not value:
        raise ValueError(f"Environment variable '{name}' is not set.")
    return value


def get_custom_environment() -> PayrocEnvironment:
    """
    Get custom environment from environment variables or fall back to UAT.
    
    Checks for PAYROC_API_BASE_URL and PAYROC_IDENTITY_BASE_URL environment variables.
    If both are set, creates a custom environment. Otherwise, returns UAT environment.
    
    Returns:
        PayrocEnvironment configured with custom URLs or UAT defaults
    """
    api_base_url = os.environ.get("PAYROC_API_BASE_URL")
    identity_base_url = os.environ.get("PAYROC_IDENTITY_BASE_URL")
    
    # If custom URLs are provided, use them
    if api_base_url and identity_base_url:
        return PayrocEnvironment(api=api_base_url, identity=identity_base_url)
    
    # Otherwise, fall back to UAT
    return PayrocEnvironment.UAT


@pytest.fixture(scope="session")
def payments_client():
    """
    Create a Payroc client configured for payments using custom or UAT environment.
    
    Requires PAYROC_API_KEY_PAYMENTS environment variable (falls back to PAYROC_API_KEY).
    Optionally uses PAYROC_API_BASE_URL and PAYROC_IDENTITY_BASE_URL for custom environment.
    """
    api_key = get_env("PAYROC_API_KEY_PAYMENTS", "PAYROC_API_KEY")
    environment = get_custom_environment()
    return Payroc(api_key=api_key, environment=environment)


@pytest.fixture(scope="session")
def generic_client():
    """
    Create a Payroc client configured for generic operations using custom or UAT environment.
    
    Requires PAYROC_API_KEY_GENERIC environment variable (falls back to PAYROC_API_KEY).
    Optionally uses PAYROC_API_BASE_URL and PAYROC_IDENTITY_BASE_URL for custom environment.
    """
    api_key = get_env("PAYROC_API_KEY_GENERIC", "PAYROC_API_KEY")
    environment = get_custom_environment()
    return Payroc(api_key=api_key, environment=environment)


@pytest.fixture(scope="session")
def terminal_id_avs():
    """
    Get the terminal ID with AVS enabled.
    
    Requires TERMINAL_ID_AVS environment variable.
    """
    return get_env("TERMINAL_ID_AVS")


@pytest.fixture(scope="session")
def terminal_id_no_avs():
    """
    Get the terminal ID without AVS.
    
    Requires TERMINAL_ID_NO_AVS environment variable.
    """
    return get_env("TERMINAL_ID_NO_AVS")
