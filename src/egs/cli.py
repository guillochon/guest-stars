"""egs fetch | build-eras | extract | match | all | assyrian | diaries | roman | timeline | infographic"""
import os
import sys


def _low_priority():
    """Keep the machine responsive: run at below-normal priority."""
    try:
        if os.name == "nt":
            import ctypes
            k = ctypes.windll.kernel32
            k.SetPriorityClass(k.GetCurrentProcess(), 0x00004000)
        else:
            os.nice(10)
    except Exception:
        pass


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    _low_priority()
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd == "build-eras":
        from .eras import build
        return build()
    if cmd in ("assyrian", "diaries"):
        from . import oracc
        oracc.fetch()
        oracc.extract(cmd)
        return oracc.report(cmd)
    if cmd == "timeline":
        from .timeline import build
        return build()
    if cmd == "infographic":
        from .infographic import draw
        return draw()
    if cmd == "roman":
        from . import roman
        roman.fetch()
        return roman.extract()
    if cmd in ("fetch", "all"):
        from .fetch import fetch
        fetch()
    if cmd in ("extract", "all"):
        from .extract import run
        run()
    if cmd in ("match", "all"):
        from .match import run
        run()
    if cmd not in ("fetch", "extract", "match", "all"):
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
