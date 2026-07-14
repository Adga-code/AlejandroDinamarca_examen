import os

def s():
  os.system("cls")

s()

global productos
global stock
productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
}
stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
}


def categorias():
  print("Ingrese la categoria")
  cat = input("---> ").upper()

  total = 0

  for i in stock:
    if productos[i][1].upper() == cat:
      total += stock[i][1]
  
  print(f"Hay un total de {total} elementos de esa categoria")
  input("... Presione cualquier tecla para continuar")
  s()


def busca_rango(minn, maxx):
  prod = []
  for i in stock:
    if stock[i][0] in range (minn,maxx+1) and stock[i][1] > 0:
      prod.append(f"{productos[i][0]}--{i}")

  if prod == []:
    print("No hay productos en ese rango de precios.")
    return
  
  prod.sort()

  print("PRODUCTOS--------------------------------------")
  for i in prod:
    print(f"Poducto: {i}")
    print("-----------------------------")


def actualizar_precio(codigo,precio):
  global stock
  if codigo not in stock:
    return False
  else:
    stock[codigo][0] = precio
    return True


def validar_codigo(codigo):
  if codigo.strip() == "":
    return False
  return True


def validar_nombre(nombre):
  if nombre.strip() == "":
    return False
  return True


def validar_ctegoria(categoria):
  if categoria.strip() == "":
    return False
  return True


def validar_marca(marca):
  if marca.strip() == "":
    return False
  return True


def validar_peso(peso):
  if peso <= 0:
    return False
  return True


def validar_imp(imp):
  if imp in ("S","N"):
    return True
  return False


def validar_cachoro(cachorro):
  if cachorro in ("S","N"):
    return True
  return False


def validar_precio(precio):
  if precio <= 0:
    return False
  return True


def validar_unidades(uni):
  if uni < 0:
    return False
  return True


def agregar_producto(codigo,nombre,categoria,marca,imp,cachorro,precio,uni):
  global productos
  global stock
  if codigo in stock:
    return False
    
  productos[codigo] = [nombre,categoria,marca,peso,imp == "S", cachorro == "S"]
  stock[codigo] = [precio,uni]

  return True


def eliminar(codigo):
  global stock
  global productos
  if codigo in stock:
    stock.pop(codigo)
    productos.pop(codigo)
    return True
  else:
    return False



while True:
  while True:
    try:
      print("MENU PRINCIPAL")
      print("1. Unidades por categoria")
      print("2. Búsqueda de productos por rango de precio")
      print("3. Actualizar pecio de producto")
      print("4. Agregar producto")
      print("5. Eliminar producto")
      print("6. Salir")
      opc = int(input("---> "))
      s()

      if opc not in range (1,7):
        raise

      break

    except:
      s()
      print("Valor invalido")
  
  match opc:
    case 1:
      categorias()
    
    case 2:
      while True:
        try:
          print("Ingrese el rango menor")
          minn = int(input("---> "))

          print("")

          print("Ingrese el rango mayor")
          maxx = int(input("---> "))
          s()
          if maxx < minn:
            raise ZeroDivisionError
          if maxx < 0 or minn < 0:
            raise
        
          break

        except ZeroDivisionError:
          print("El valor mayor debe ser mayor al valor menor")

        except:
          s()
          print("Debe ingresar valores enteros y validos")
          input("... Presione cualquier tecla para continuar")
      busca_rango(minn,maxx)
    case 3:
      while True:
        print("Ingrese el codigo del producto a actualizar")
        codigo = str(input("---> ")).upper()
        s()

        try:
          print("Ingrese el nuevo precio")
          precio = int(input("---> "))
          s()
          if precio < 0:
            raise
          funciono = actualizar_precio(codigo, precio)
          if funciono:
            print("Precio actualizado")
          else:
            print("El codigo no existe")
        except:
          s()
          print("Valor Invalido")



        print("¿Desea actualizar otro precio (s/n)?")
        resp = str(input("---> ")).upper()
        s()

        if resp == "N":
          break

    case 4:
      while True:
        print("Ingrese el codigo del producto")
        codigo = input("---> ").upper()
        s()
        if not validar_codigo(codigo):
          print("El codigo no puede ser espacios en blanco")
          break

        print("Ingrese el nombre del producto")
        nombre = input("---> ")
        s()
        if not validar_nombre(nombre):
          print("El nombre no puede ser espacios en blanco")
          break

        print("Ingrese la categoria del producto")
        categoria = input("---> ")
        s()
        if not validar_ctegoria(categoria):
          print("La categoria no puede ser espacios en blanco")
          break
        
        print("Ingrese la marca del producto")
        marca = input("---> ")
        s()
        if not validar_marca(marca):
          print("La marca no puede ser espacios en blanco")
          break

        try:
          print("Ingrese el peso del producto")
          peso = float(input("---> "))
          s()
          if not validar_peso(peso):
            print("El peso no puede ser menor o igual a 0")
            break
        except:
          print("El peso debe ser un numero entero o decimal")
          break

        print("Es importado (s/n)?")
        imp = input("---> ").upper()
        s()
        if not validar_imp(imp):
          print("La respuesta no es valida")
          break

        print("Es para cachorro (s/n)?")
        cachorro = input("---> ").upper()
        s()
        if not validar_cachoro(cachorro):
          print("La respuesta no es valida")
          break
          
        try:
          print("Ingrese el precio del producto")
          precio = float(input("---> "))
          s()
          if not validar_precio(precio):
            print("El precio no puede ser menor o igual a 0")
            break
        except:
          print("El precio debe ser un numero entero")
          break

        try:
          print("Ingrese las unidades del producto")
          uni = float(input("---> "))
          s()
          if not validar_unidades(uni):
            print("Las unidades no puede ser menor a 0")
            break
        except:
          print("Las unidades deben ser un numero entero")
          break
        
        exito = agregar_producto(codigo,nombre,categoria,marca,imp,cachorro,precio,uni)

        if exito:
          print("Producto agregado")
        else:
          print("El codigo ya existia")
        
        break

    case 5:
      print("Ingrese el codigo del producto")
      codigo = input("---> ").upper()

      if eliminar(codigo):
        print("Producto eliminado")
      else:
        print("El código no existe")
    
    case 6:
      s()
      print("Programa finalizado")
      break