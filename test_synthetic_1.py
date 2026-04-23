"""Test that load_only fields are excluded from serialization
and dump_only fields are included in serialization."""

from marshmallow import Schema, fields


class VisibilitySchema(Schema):
    name = fields.Str()
    password = fields.Str(load_only=True)
    created_at = fields.Str(dump_only=True)


class TestFieldVisibility:
    def test_load_only_excluded_from_dump(self):
        """load_only fields should NOT appear in dump output."""
        schema = VisibilitySchema()
        data = {"name": "Alice", "password": "secret123", "created_at": "2024-01-01"}
        result = schema.dump(data)
        assert "name" in result
        assert "password" not in result, (
            "load_only field 'password' should not appear in serialized output"
        )

    def test_dump_only_included_in_dump(self):
        """dump_only fields SHOULD appear in dump output."""
        schema = VisibilitySchema()
        data = {"name": "Alice", "password": "secret123", "created_at": "2024-01-01"}
        result = schema.dump(data)
        assert "name" in result
        assert "created_at" in result, (
            "dump_only field 'created_at' should appear in serialized output"
        )
