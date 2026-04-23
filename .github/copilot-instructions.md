# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest tests/test_context.py::TestContext::test_context_function tests/test_context.py::TestContext::test_context_method tests/test_context.py::TestContext::test_function_field_handles_bound_serializer tests/test_context.py::TestContext::test_nested_fields_inherit_context tests/test_schema.py::TestDeeplyNestedListLoadOnly::test_load_only tests/test_schema.py::TestDeeplyNestedLoadOnly::test_load_only tests/test_schema.py::TestFromDict::test_meta_options_are_applied tests/test_schema.py::TestLoadOnly::test_load_only tests/test_schema.py::TestNestedSchema::test_nested_function_field tests/test_schema.py::TestNestedSchema::test_nested_method_field tests/test_schema.py::test_custom_field tests/test_schema.py::test_data_key_collision[None] tests/test_schema.py::test_datetime_formatted_field tests/test_schema.py::test_datetime_iso_field tests/test_schema.py::test_function_field tests/test_schema.py::test_method_field tests/test_schema.py::test_nested_lambda tests/test_serialization.py::TestFieldSerialization::test_method_field_does_not_swallow_attribute_error tests/test_serialization.py::TestFieldSerialization::test_serialize_with_load_only_param -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
