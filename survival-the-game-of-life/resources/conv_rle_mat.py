import numpy as np

def conv(s):
    mat = [[]]
    i = 0
    l = 0  # ligne

    while i < len(s) - 1:
        n = ''  # nb de cellules de meme type qui se suivent
        while i < len(s) and s[i] not in 'ob$':
            n += s[i]
            i += 1
        if n == '':
            n = 1
        n = int(n)
        j = 0

        if i < len(s) and s[i] == 'b':
            while j < n:
                mat[l].append(0)
                j += 1
        elif i < len(s) and s[i] == 'o':
            while j < n:
                mat[l].append(1)
                j += 1

        if i < len(s) and s[i] == '$':
            mat.append([])
            l += 1
        i += 1
    max_len = max(len(sublist) for sublist in mat)
    mat = [sublist + [0] * (max_len - len(sublist)) for sublist in mat]

    return np.array(mat)

def conv_ennemy(s):
    mat = [[]]
    i = 0
    l = 0  # ligne

    while i < len(s) - 1:
        n = ''  # nb de cellules de meme type qui se suivent
        while i < len(s) and s[i] not in 'ob$':
            n += s[i]
            i += 1
        if n == '':
            n = 1
        n = int(n)
        j = 0

        if i < len(s) and s[i] == 'b':
            while j < n:
                mat[l].append(0)
                j += 1
        elif i < len(s) and s[i] == 'o':
            while j < n:
                mat[l].append(2)
                j += 1

        if i < len(s) and s[i] == '$':
            mat.append([])
            l += 1
        i += 1
    max_len = max(len(sublist) for sublist in mat)
    mat = [sublist + [0] * (max_len - len(sublist)) for sublist in mat]
    return np.array(mat)

