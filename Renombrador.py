import os
path = "C:/Users/riosj/OneDrive/Escritorio/Nueva carpeta"

contador = 21
for file in os.listdir(path):
    if file.endswith('.jpg'):
        old = os.path.join(path, file)
        new = os.path.join(path, f"{contador}.jpg")
        os.rename(old, new)
        print(f"renombrando archivo: {file} a:{contador}.jpg")
        contador += 1

print("renombrado de archivos completado")
