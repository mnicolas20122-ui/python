def comptar_vocals(paraula):
    p = paraula.lower()
    a = p.count("a") + p.count("à") + p.count("á")
    e = p.count("e") + p.count("è") + p.count("é")
    i = p.count("i") + p.count("í") + p.count("ï")
    o = p.count("o") + p.count("ò") + p.count("ó")
    u = p.count("u") + p.count("ú") + p.count("ü")
    print("Hi ha " + str(a) + " a's, " + str(e) + " e's, " + str(i) + " i's, " + str(o) + " o's i " + str(u) + " u's")

paraula = input("Pon una palabra: ")
comptar_vocals(paraula)