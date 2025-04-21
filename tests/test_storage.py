from bgarden import storage


def test_slugify_basic():
    assert storage.slugify("Hello World!").startswith("hello-world")

