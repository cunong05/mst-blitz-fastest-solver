import os


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n = nums[0]
    out_id = name[:-3] if name.endswith(".in") else name

    if n <= 1:
        ans = 0
    else:
        # triples start at index 2: u, v, w repeating.
        # Build (weight, u, v) with C-speed zip (no Python-level filter:
        # a self-loop is skipped by the union-find equality check anyway,
        # and filtering in Python costs more than it saves in the sort).
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        p = parent
        s = size

        total = 0
        taken = 0
        need = n - 1
        for ew, eu, ev in edges:
            # find with path halving, inlined for speed
            ru = eu
            while p[ru] != ru:
                p[ru] = p[p[ru]]
                ru = p[ru]
            rv = ev
            while p[rv] != rv:
                p[rv] = p[p[rv]]
                rv = p[rv]
            if ru != rv:
                if s[ru] < s[rv]:
                    ru, rv = rv, ru
                p[rv] = ru
                s[ru] += s[rv]
                total += ew
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_id + ".out"), "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
