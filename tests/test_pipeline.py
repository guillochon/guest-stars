from egs.eras import add_years, numeral
from egs.extract import Dater
from egs.parse import parse


def year_at(text, scope="han"):
    d = Dater(scope)
    st = d.scan(text, [(0, "")])[-1][1]
    return add_years(st["start"], st["n"])


def test_numeral():
    assert numeral("元") == 1
    assert numeral("十七") == 17
    assert numeral("二十三") == 23
    assert numeral("十有四") == 14
    assert numeral("廿一") == 21
    assert numeral("百") is None


def test_no_year_zero():
    assert add_years(-2, 2) == -1
    assert add_years(-2, 3) == 1


def test_known_dates():
    assert year_at("元光元年六月客星見于房") == -134
    assert year_at("中平二年十月癸亥客星出南門中") == 185
    assert year_at("昭公十七年冬有星孛于大辰") == -525
    assert year_at("孝文後二年正月") == -162
    assert year_at("建元元年冬十月。二年春") == -139
    assert year_at("於是改元為建武大赦天下二年春正月") == 26


def test_other_states_duke_is_not_lu():
    assert Dater("han").scan("齊桓公三年春", [(0, "")])[-1][1] is None


def test_milky_way_is_not_an_era():
    # 天漢 here is the Milky Way; the year stays 建元三年.
    assert year_at("建元三年三月有星孛于注張至於天漢三年四月有星孛于天紀") == -138


def test_commentary_is_masked():
    doc = parse("# meta\n<pb:x>¶\n彗孛飛流(張晏曰/彗所以)日月薄食¶\n")
    assert doc.text == "彗孛飛流張晏曰彗所以日月薄食"
    assert bytes(doc.comm) == bytes([0] * 4 + [1] * 6 + [0] * 4)


def test_era_spelling():
    """The table and the text use the same characters, so that an era is found and gets its own year."""
    from egs.eras import load_eras
    from egs.parse import VARIANTS

    eras = load_eras()
    assert [name for name in eras if name != name.translate(VARIANTS)] == []
    for name, first in {"咸康": 335, "咸通": 860, "咸平": 998, "大曆": 766, "慶曆": 1041, "升平": 357}.items():
        assert first in [start for start, _, _ in eras[name.translate(VARIANTS)]], name
