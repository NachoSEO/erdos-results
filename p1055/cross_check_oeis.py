#!/usr/bin/env python3
"""Cross-check the search against the published complete lists of class-13, 14 and 15 primes
(OEIS A090468, A129474, A129475; first 10000 terms each, b-files by D. A. Corneth and
J. McCranie). The b-files are not redistributed here: download them first, e.g.
  curl -O https://oeis.org/A090468/b090468.txt   (and b129474.txt, b129475.txt)
and dump the search levels with
  BEAM_DUMP=16 ./build/beam build/census_c8.txt 1000000000 8 16 300000 build/dump
Usage: python3 cross_check_oeis.py DUMP_PREFIX BFILE_DIR
Reports, per class, how many of the OEIS terms the search found, the first one it missed,
and whether it found any prime in that range that the OEIS list does not have (it must not).
"""
import sys
pre, bdir = sys.argv[1], sys.argv[2]
for c, a in [(13, '090468'), (14, '129474'), (15, '129475')]:
    ours = set(int(l) for l in open('%s.level%d.txt' % (pre, c)))
    oe = [int(l.split()[1]) for l in open('%s/b%s.txt' % (bdir, a)) if l[:1].isdigit()]
    top = max(oe)
    miss = [x for x in oe if x not in ours]
    extra = sorted(x for x in ours if x <= top and x not in set(oe))
    print('class %d: OEIS A%s has %d terms up to %d; search found %d of them; first missed %s; '
          'search primes in range not in OEIS: %d' % (c, a, len(oe), top, len(oe) - len(miss), miss[0] if miss else '-', len(extra)))
    assert not extra
