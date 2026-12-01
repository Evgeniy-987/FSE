import os

AUTHOR = "Eugeniy"                 # первая строка выходного файла — ваше имя
TITLE = "Genetic Searching"        # вторая строка — заголовок
SEPARATOR = "-" * 70               # линия из тире между операциями
AMINO_ACIDS = "ACDEFGHIKLMNPQRSTVWY"  # 20 аминокислот в алфавитном порядке


def decode(chain):
    result = ""
    count = 1
    for symbol in chain:
        if symbol.isdigit():
            count = int(symbol)          
        else:
            result += symbol * count     
            count = 1                    
    return result


def read_proteins(file_name):
    proteins = {}
    with open(file_name, encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue                 # пропускаем пустые строки
            parts = line.strip().split("\t")
            name = parts[0]
            organism = parts[1]
            chain = decode(parts[2])
            proteins[name] = [organism, chain]
    return proteins


def search(proteins, sequence, out):
    out.write("organism                 protein\n")
    found = False
    for name in proteins:
        organism = proteins[name][0]
        chain = proteins[name][1]
        if sequence in chain:
            out.write(organism.ljust(20) + "     " + name + "\n")
            found = True
    if not found:
        out.write("NOT FOUND\n")


def diff(proteins, name1, name2, out):
    out.write("amino-acids difference:\n")

    missing = []
    if name1 not in proteins:
        missing.append(name1)
    if name2 not in proteins:
        missing.append(name2)
    if len(missing) > 0:
        out.write("MISSING: " + ", ".join(missing) + "\n")
        return

    chain1 = proteins[name1][1]
    chain2 = proteins[name2][1]

    difference = abs(len(chain1) - len(chain2))
    for i in range(min(len(chain1), len(chain2))):
        if chain1[i] != chain2[i]:
            difference += 1
    out.write(str(difference) + "\n")


def mode(proteins, name, out):
    out.write("amino-acid occurs:\n")

    if name not in proteins:
        out.write("MISSING: " + name + "\n")
        return

    chain = proteins[name][1]
    best_letter = ""
    best_count = 0
    for letter in AMINO_ACIDS:
        count = chain.count(letter)
        if count > best_count:
            best_letter = letter
            best_count = count
    out.write(best_letter + "          " + str(best_count) + "\n")


def solve(sequences_file, commands_file, output_file):
    proteins = read_proteins(sequences_file)

    with open(output_file, "w", encoding="utf-8") as out:
        out.write(AUTHOR + "\n")
        out.write(TITLE + "\n")
        out.write(SEPARATOR + "\n")

        number = 0
        with open(commands_file, encoding="utf-8") as commands:
            for line in commands:
                if line.strip() == "":
                    continue
                parts = line.strip().split("\t")
                command = parts[0]
                number += 1
                num = str(number).zfill(3)  

                if command == "search":
                    sequence = decode(parts[1])   
                    out.write(num + "   search   " + sequence + "\n")
                    search(proteins, sequence, out)
                elif command == "diff":
                    out.write(num + "   diff   " + parts[1] + "   " + parts[2] + "\n")
                    diff(proteins, parts[1], parts[2], out)
                elif command == "mode":
                    out.write(num + "   mode   " + parts[1] + "\n")
                    mode(proteins, parts[1], out)

                out.write(SEPARATOR + "\n")

folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "A4_data")

for i in range(3):
    sequences_file = os.path.join(folder, "sequences." + str(i) + ".txt")
    commands_file = os.path.join(folder, "commands." + str(i) + ".txt")
    output_file = os.path.join(folder, "genedata." + str(i) + ".txt")
    solve(sequences_file, commands_file, output_file)
    print("Создан файл", output_file)
