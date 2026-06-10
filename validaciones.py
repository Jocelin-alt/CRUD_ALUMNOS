def validar_telefono(telefono):
    return telefono.isdigit() and len(telefono) == 10

def validar_curp(curp):
    return len(curp) == 18

def validar_vacio(texto):
    return texto.strip() != ""