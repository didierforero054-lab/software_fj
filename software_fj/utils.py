def escribir_log(mensaje):
    with open("logs.txt", "a", encoding="utf-8") as file:
        file.write(mensaje + "\n")
        
