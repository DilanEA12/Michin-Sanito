def clasificar_costo(costo):
    if costo <= 100000:
        return("servicio de bajo costo")
    elif costo >= 100000 and costo < 350000:
        return("Servicio de costo medio")
    elif costo >= 350000:
        return("Servicio de alto costo")
    else:
        print("Costo invalido")