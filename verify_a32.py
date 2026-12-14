"""Build and independently verify two finite constant-weight-code certificates."""
import argparse
from collections import deque
import hashlib
import json
from pathlib import Path

A32 = "A(32,12,15)"
MASK = 2**32 - 1
ANCHOR = 0xC52E81A7

def mul(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 32:
            a ^= 0x25
    return result

def power(a, n):
    result = 1
    for _ in range(n):
        result = mul(result, a)
    return result

def trace(a):
    result = 0
    for _ in range(5):
        result ^= a
        a = mul(a, a)
    return result

def distance(a, b):
    return (a ^ b).bit_count()

def pool(anchored=False):
    linear = set()
    for a in range(32):
        for b in range(32):
            linear.add(sum(trace(mul(a, power(x, 5)) ^ mul(b, x)) << x
                           for x in range(32)))
    offsets = (0x6A596556 ^ 0xFFFFFFFE, 0x0A840024 ^ 1)
    sides = tuple(sorted(v ^ o for v in linear if (v ^ o).bit_count() == 15)
                  for o in offsets)
    if anchored:
        sides = tuple([v for v in side if distance(v, ANCHOR) >= 12] for side in sides)
    return sides

def hexwords(words):
    return [f"{v:08X}" for v in words]

def fingerprint(left, right, anchored):
    obj = {"problem": A32, "left": hexwords(left), "right": hexwords(right),
           "anchor": hexwords([ANCHOR])[0] if anchored else None}
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

def make(anchored=False):
    left, right = pool(anchored)
    edges = {u: [v for v in right if distance(u, v) < 12] for u in left}
    mate_r = {}
    for root in left:
        queue = deque([root])
        seen_l = {root}
        previous_r = {}
        previous_l = {root: None}
        while queue:
            u = queue.popleft()
            end = False
            for v in edges[u]:
                if v in previous_r:
                    continue
                previous_r[v] = u
                if v not in mate_r:
                    while v is not None:
                        u = previous_r[v]
                        mate_r[v] = u
                        v = previous_l[u]
                    end = True
                    break
                partner = mate_r[v]
                if partner not in seen_l:
                    seen_l.add(partner)
                    previous_l[partner] = v
                    queue.append(partner)
            if end:
                break
    mate_l = {u: v for v, u in mate_r.items()}
    reach_l = set(left) - set(mate_l)
    reach_r = set()
    queue = deque(sorted(reach_l))
    while queue:
        u = queue.popleft()
        for v in edges[u]:
            if v == mate_l.get(u) or v in reach_r:
                continue
            reach_r.add(v)
            partner = mate_r.get(v)
            if partner is not None and partner not in reach_l:
                reach_l.add(partner)
                queue.append(partner)
    witness = sorted(reach_l | (set(right) - reach_r) | ({ANCHOR} if anchored else set()))
    return {"schema": "house-of-ai/a32-matching-v1", "problem": A32,
            "anchored": anchored, "pool_sha256": fingerprint(left, right, anchored),
            "witness": hexwords(witness),
            "matching": [hexwords([u, v]) for v, u in sorted(mate_r.items())]}

def parse(x):
    if not isinstance(x, str) or len(x) != 8 or any(c not in "0123456789ABCDEF" for c in x):
        raise ValueError("expected a canonical 32-bit hexadecimal word")
    return int(x, 16)

def verify(cert):
    if cert.get("schema") != "house-of-ai/a32-matching-v1" or cert.get("problem") != A32:
        raise ValueError("unsupported certificate")
    anchored = cert.get("anchored")
    if type(anchored) is not bool:
        raise ValueError("invalid scope flag")
    left, right = map(set, pool(anchored))
    if left & right or cert["pool_sha256"] != fingerprint(sorted(left), sorted(right), anchored):
        raise ValueError("pool fingerprint mismatch")
    allowed = left | right | ({ANCHOR} if anchored else set())
    witness = list(map(parse, cert["witness"]))
    if len(set(witness)) != len(witness) or not set(witness) <= allowed:
        raise ValueError("duplicate witness word or word outside scoped pool")
    if anchored and ANCHOR not in witness:
        raise ValueError("required anchor absent")
    for i, word in enumerate(witness):
        if word.bit_count() != 15 or any(distance(word, other) < 12 for other in witness[:i]):
            raise ValueError("witness violates weight or distance")
    used = set()
    for row in cert["matching"]:
        if not isinstance(row, list) or len(row) != 2:
            raise ValueError("matching edge requires two endpoints")
        u, v = map(parse, row)
        if u not in left or v not in right or u in used or v in used or distance(u, v) >= 12:
            raise ValueError("matching repeats an endpoint or contains an invalid conflict")
        used.update([u, v])
    hi = len(allowed) - len(used) // 2
    if len(witness) > hi:
        raise ValueError("inconsistent certificate")
    return {"scope": "generated two-layer pool with required anchor" if anchored else "generated two-layer pool",
            "pool_size": len(allowed), "pool_sha256": cert["pool_sha256"], "witness_size": len(witness),
            "minimum_distance": min((distance(u, v) for i,u in enumerate(witness) for v in witness[:i]), default=None),
            "distance_14_pairs": sum(distance(u, v)==14 for i,u in enumerate(witness) for v in witness[:i]),
            "upper_bound_in_scope": hi, "exact_in_scope": len(witness) == hi, "global_upper_bound": None}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    run = sub.add_parser("replay")
    run.add_argument("--anchored", action="store_true")
    run.add_argument("--output", type=Path)
    sub.add_parser("verify").add_argument("certificate", type=Path)
    args = parser.parse_args()
    cert = make(args.anchored) if args.cmd == "replay" else json.loads(args.certificate.read_text())
    result = verify(cert)
    if args.cmd == "replay" and args.output:
        with args.output.open("x") as fd:
            fd.write(json.dumps(cert, indent=2) + "\n")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
