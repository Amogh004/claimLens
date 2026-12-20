from claimlens.checksum import file_checksum


def test_same_content_gives_same_checksum(tmp_path):

    a = tmp_path / "a.jpg"
    b = tmp_path / "b.jpg"
    a.write_bytes(b"Hi Hello Kitty")
    b.write_bytes(b"Hi Hello Kitty")

    assert file_checksum(a) == file_checksum(b)
    assert len(file_checksum(a)) == 64


def test_different_content_gives_different_checksum(tmp_path):

    a = tmp_path / "a.jpg"
    b = tmp_path / "b.jpg"
    a.write_bytes(b"Hello")
    b.write_bytes(b"Heyy")

    assert file_checksum(a) != file_checksum(b)
    assert len(file_checksum(a)) == 64
