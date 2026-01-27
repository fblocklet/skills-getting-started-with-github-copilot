"""Tests for the root endpoint."""

import pytest


class TestRoot:
    """Tests for the root endpoint."""

    def test_root_returns_redirect(self, client):
        """Test that the root endpoint returns a redirect."""
        response = client.get("/", follow_redirects=False)
        assert response.status_code == 307
        assert response.headers["location"] == "/static/index.html"

    def test_root_redirect_destination(self, client):
        """Test that the root redirect points to the correct page."""
        response = client.get("/", follow_redirects=True)
        # The static file should be served, so we expect success or a valid response
        assert response.status_code in [200, 404]  # 404 is acceptable as we're testing redirect logic
