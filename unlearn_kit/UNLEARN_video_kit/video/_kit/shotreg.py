def make():
    SHOTS = []

    def shot(num, wi, cap_y=1500):
        def deco(fn):
            fn.num = num
            SHOTS.append((wi, fn, cap_y))
            return fn
        return deco
    return SHOTS, shot
