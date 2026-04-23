# /// script
# requires-python = ">=3.9"
# dependencies = [
#     "marshmallow",
# ]
# ///
"""Example demonstrating naming convention support in marshmallow.

Marshmallow provides built-in inflection utilities (camelcase, pascalcase,
kebabcase) and a `data_key_transform` Meta option for automatic field name
conversion between internal snake_case and external representations.
"""
from marshmallow import Schema, fields, camelcase, pascalcase, kebabcase


# Approach 1: Using data_key_transform Meta option (recommended)
# This automatically applies the naming convention to all fields.


class CamelCaseSchema(Schema):
    """Schema that uses camel-case for its external representation
    and snake-case for its internal representation.
    """

    class Meta:
        data_key_transform = staticmethod(camelcase)


class PascalCaseSchema(Schema):
    """Schema that uses PascalCase for its external representation."""

    class Meta:
        data_key_transform = staticmethod(pascalcase)


class KebabCaseSchema(Schema):
    """Schema that uses kebab-case for its external representation."""

    class Meta:
        data_key_transform = staticmethod(kebabcase)


# Approach 2: Using on_bind_field hook (for custom transformations)
# This gives full control over field name conversion.


class CustomInflectionSchema(Schema):
    """Schema using on_bind_field for custom naming logic."""

    def on_bind_field(self, field_name, field_obj):
        field_obj.data_key = camelcase(field_obj.data_key or field_name)


# -----------------------------------------------------------------------------


class UserSchema(CamelCaseSchema):
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)
    email_address = fields.Email()


class ArticleSchema(PascalCaseSchema):
    article_title = fields.Str(required=True)
    published_date = fields.Date()
    word_count = fields.Int()


class ConfigSchema(KebabCaseSchema):
    max_retries = fields.Int()
    timeout_seconds = fields.Float()
    enable_logging = fields.Bool()


if __name__ == "__main__":
    # CamelCase demo
    schema = UserSchema()
    loaded = schema.load({"firstName": "David", "lastName": "Bowie"})
    print("CamelCase - Loaded data:")
    print(loaded)
    dumped = schema.dump(loaded)
    print("CamelCase - Dumped data:")
    print(dumped)

    print()

    # PascalCase demo
    schema = ArticleSchema()
    loaded = schema.load({"ArticleTitle": "Hello World"})
    print("PascalCase - Loaded data:")
    print(loaded)
    dumped = schema.dump(loaded)
    print("PascalCase - Dumped data:")
    print(dumped)

    print()

    # KebabCase demo
    schema = ConfigSchema()
    loaded = schema.load({"max-retries": 3, "timeout-seconds": 30.0})
    print("KebabCase - Loaded data:")
    print(loaded)
    dumped = schema.dump(loaded)
    print("KebabCase - Dumped data:")
    print(dumped)
