import sys
from types import ModuleType
from unittest.mock import patch

from backend.database.connection import execute_query
from backend.database.models import init_database
from tests.support import LiveApiTestCase, http_request


class PluginHookTests(LiveApiTestCase):
    def test_optional_spa_paths_serve_app_without_plugins(self):
        for path in ("/international", "/coloading"):
            status, _, body = http_request(self.base_url, "GET", path)
            self.assertEqual(status, 200)
            self.assertIn(b"loadEcoModules", body)

    def test_database_initialization_runs_plugin_on_each_startup(self):
        plugin = ModuleType("backend.database.migrations_dev2")
        calls = []

        def run_migrations(conn, dialect):
            self.assertEqual(dialect, "sqlite")
            calls.append(dialect)
            conn.cursor().execute("CREATE TABLE IF NOT EXISTS plugin_probe (id INTEGER)")

        plugin.run_migrations = run_migrations
        with patch.dict(sys.modules, {plugin.__name__: plugin}):
            init_database()
            init_database()

        self.assertEqual(execute_query("SELECT id FROM plugin_probe"), [])
        self.assertEqual(calls, ["sqlite", "sqlite"])

    def test_router_plugin_is_registered_on_app_import(self):
        import runpy

        from fastapi import APIRouter

        plugin = ModuleType("backend.routers.coloading")
        plugin.router = APIRouter()

        @plugin.router.get("/api/plugin-probe")
        def plugin_probe():
            return {"loaded": True}

        with patch.dict(sys.modules, {plugin.__name__: plugin}):
            application = runpy.run_module("backend.main", run_name="plugin_probe")["app"]

        self.assertIn("/api/plugin-probe", application.openapi()["paths"])
