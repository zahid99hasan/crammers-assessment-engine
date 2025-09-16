#!/bin/bash
export ENV=test
echo "--- Setting up test database ---"
/.ve/bin/alembic upgrade head
echo "--- Test database setup complete ---"
