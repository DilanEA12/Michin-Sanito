def validar_credenciales(numero_intentos, nombre_usuario, contraseña_usuario):
    contador = 0
    usuario_bd = "dilan"
    contraseña_bd = "12345678"
    while(contador < numero_intentos):

        if(nombre_usuario == usuario_bd and contraseña_usuario == contraseña_bd):
            print ("Excelente mi papá")
            return True
        else:
            print ("Chao cheo")

            contador += 1

            return False
        
        
    
        
    
