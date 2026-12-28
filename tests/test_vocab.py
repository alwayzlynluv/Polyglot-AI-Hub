"""Checks that run on every change to the word lists."""
import polyglot_flow as pf


def test_files_load():
    """All three word lists open and have words in them."""
    assert len(pf.load_hsk()) > 0
    assert len(pf.load_jlpt()) > 0
    assert len(pf.load_topik()) > 0


def test_every_word_has_a_reading_and_a_meaning():
    """No blanks. Korean has no reading column because Hangul is the reading."""
    assert pf.load_hsk()[["PINYIN", "English"]].notna().all().all()
    assert pf.load_jlpt()[["Furigana", "English"]].notna().all().all()
    assert pf.load_topik()["English"].notna().all()


def test_no_word_appears_twice():
    """Each word shows up once in its own language."""
    words = pf.load_all()
    assert not words.duplicated(["Word", "Lang"]).any()