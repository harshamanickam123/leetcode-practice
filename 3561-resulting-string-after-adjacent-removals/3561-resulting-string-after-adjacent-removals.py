class Solution:
    def resultingString(self, s: str) -> str:
        l=['ab', 'ba', 'bc', 'cb', 'cd', 'dc',
             'de', 'ed', 'ef', 'fe', 'fg', 'gf',
             'gh', 'hg', 'hi', 'ih', 'ij', 'ji',
             'jk', 'kj', 'kl', 'lk', 'lm', 'ml',
             'mn', 'nm', 'no', 'on', 'op', 'po',
             'pq', 'qp', 'qr', 'rq', 'rs', 'sr',
             'st', 'ts', 'tu', 'ut', 'uv', 'vu',
             'vw', 'wv', 'wx', 'xw', 'xy', 'yx',
             'yz', 'zy', 'za', 'az']
        x=[]
        for i in s:
            if x:
                p=x[-1]+i
                if p in l:
                    x.pop()
                    continue
            x.append(i)
        return "".join(x)