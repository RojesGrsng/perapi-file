from perapi import batalkan, rapikan


def test_rapikan_lalu_batalkan(tmp_path):
    (tmp_path / "a.JPG").write_text("x")
    (tmp_path / "b.xyz").write_text("y")
    assert rapikan(tmp_path) == 2
    assert (tmp_path / "Gambar" / "a.JPG").exists()
    assert (tmp_path / "Lainnya" / "b.xyz").exists()
    assert batalkan(tmp_path) == 2
    assert (tmp_path / "a.JPG").exists()


def test_tidak_menimpa(tmp_path):
    (tmp_path / "Dokumen").mkdir()
    (tmp_path / "Dokumen" / "a.txt").write_text("lama")
    (tmp_path / "a.txt").write_text("baru")
    rapikan(tmp_path)
    assert (tmp_path / "Dokumen" / "a.txt").read_text() == "lama"
    assert (tmp_path / "Dokumen" / "a (1).txt").read_text() == "baru"