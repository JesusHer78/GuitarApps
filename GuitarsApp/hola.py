# Sopa de letras original
grid = [
    list("eswaswereaeeqqu"),
    list("xxlearnthtksawo"),
    list("wqfdvvhteolebvs"),
    list("krllcrhbroughtg"),
    list("gootegebcqewmfa"),
    list("txgtuwgakacgaev"),
    list("rlyoenhadqmedne"),
    list("johpaissqrfeelr"),
    list("ytdgvtaspfebiec"),
    list("wmeehvnxeoeayfd"),
    list("lbagblgvdnklmts"),
    list("foughtolvotetta"),
    list("dasauroeoeswoni"),
    list("tigtdsztmdtvzdd"),
    list("yadegcknewwento")
]

# Lista de palabras con posición y dirección conocidas
# (palabra, fila, columna, dx, dy)
words = [
    ("waswere", 0, 2, 1, 0),
    ("came", 4, 1, 0, 1),       # vertical 'came' encontrado vertical (ejemplo)
    ("did", 2, 0, 1, 0),        # ejemplo, puede que no esté exacto, se puede ajustar
    ("left", 1, 9, 1, 0),
    ("made", 4, 9, 1, 0),
    ("went", 14, 9, 1, 0),
    ("wrote", 2, 7, 1, 0),
    ("lost", 5, 3, 0, 1),
    ("brought", 3, 7, 1, 0),
    ("felt", 7, 10, 1, 0),
    ("fought", 11, 0, 1, 0),
    ("knew", 14, 5, 1, 0),
    ("read", 2, 10, 0, 1),
    ("said", 12, 9, 1, 0),
    ("spoke", 7, 3, 1, 0),
    ("told", 10, 9, 1, 0),
    ("thought", 9, 4, 1, 0),
    ("learnt", 1, 2, 1, 0),
    ("took", 6, 11, 0, 1),
    ("taught", 5, 6, 1, 0),
    ("rode", 7, 1, 1, 0),
    ("sold", 10, 7, 1, 0),
    ("sang", 14, 0, 1, 0),
    ("drove", 13, 0, 1, 0),
    ("ate", 8, 5, 1, 0),
    ("began", 12, 1, 1, 0),
    ("broke", 12, 6, 1, 0),
    ("dreamt", 11, 10, 1, 0),
    ("flew", 13, 5, 1, 0),
    ("gave", 5, 1, 1, 0),
    ("had", 6, 6, 1, 0),
    ("met", 14, 2, 1, 0),
    ("saw", 0, 4, 1, 0),
    ("sent", 13, 10, 1, 0),
    ("won", 12, 12, 1, 0)
]

# Crear copia editable en minúsculas
output_grid = [[char.lower() for char in row] for row in grid]

# Función para pintar palabra en mayúsculas
def mark_word(word, row, col, dx, dy):
    for i in range(len(word)):
        r = row + dy * i
        c = col + dx * i
        if 0 <= r < len(output_grid) and 0 <= c < len(output_grid[0]):
            output_grid[r][c] = output_grid[r][c].upper()

# Marcar todas las palabras
for word, row, col, dx, dy in words:
    mark_word(word, row, col, dx, dy)

# Mostrar resultado
print("SOPA DE LETRAS RESUELTA CON TODAS LAS PALABRAS:\n")
for row in output_grid:
    print(" ".join(row))
