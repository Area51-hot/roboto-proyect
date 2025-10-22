import os
from config import *                                # importamos el token, desde el archivo config.py en la misma carpeta.
import telebot                                      # Manejar la API de Telegram previamente instalda (pip install pyTelegramBotAPI)
from telebot.types import ReplyKeyboardMarkup       # Crea los botones. Atento a las mayuculas.
from telebot.types import ReplyKeyboardRemove       # Elimina la botonera. / En ese caso al iniciar el bot con el comando "Star" y al terminar de usar una botonera para que no quede en el chat del usuario.
from telebot.types import ForceReply                # Citar mensajes /  
from telebot.types import InlineKeyboardMarkup      # Crea los botones Inline.
from telebot.types import InlineKeyboardButton      # Define los botones Inline.
import time                                         # Para dar tiempo de espera
import threading                                    # Para crear hilos
from random import randint                          # Para generar numeros aleatorios
from flask import Flask, request                    # Para crear el servidor web
from pyngrok import ngrok, conf                     # Para crear el tunel de conexion / URL Publica como endpoint para la aplicacion
from waitress import serve                         # Para crear el servidor web
import requests
from bs4 import BeautifulSoup 
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import json




""" ejemplo de todos los emojis    
🌌🔍🌠😀❤️ 🧡 💛 💚 💙🥺 🥴 😷 🤯 🤬🤖🌐🦾🤖🔌🧠🌌👽🌠👽👾🛸🚀👽🦾🤖🔌🤫 🤗 🙃 😏 🥰🤐 😇 😋 😜 🤓😍😘😗😙😚😎🤓😇🥰😋
😂🤣😅😆😹😊☺️😌😉🙂🤗🤔🤨😐😑😏😒😓😔😕🙃🤑😲🙁😖😞😟😤😢😭😩🥺😨😧😦😮😯😪😴😷🤒🤕🤢🤮🤧🥵🥶🥴😵🤯🤠🥳🥺🥰🥲😺😸😹😻
😼😽🙀😿😾🤢👍👎👏🙌🤝🙏✊🤞🤟🤘🤙👋🤚👌👈👉👆👇☝️✋👊🤛🤜👏🙌🤲✌️🤞🤟🤘👍👎👆👇☝️✋🤚🖐️🖖👋🤏✊👊✍️👐🤲🤝💪🦾🦿🦵🦶🦻
🦷🦴👂👁️‍🗨️👁️‍🔬👁️‍🗨️👄👅👁️‍🔬👁️‍🗨️👁️‍🔬👃👀👁️‍🗨️👁️‍🔬  👶👦👧🧑👨👩👱‍♂️👱‍♀️🧔👴👵👨‍⚕️👩‍⚕️👨‍🎓👩‍🎓👨‍🏫👩‍🏫👨‍⚖️👩‍⚖️👨‍🌾👩‍🌾👨‍🍳👩‍🍳👨‍🔧👩‍🔧👨‍🏭👩‍🏭👨‍💼👩‍💼👨‍🔬👩‍🔬👨‍🎨👩‍🎨👨‍🚒👩‍🚒👨‍✈️👩‍✈️👨‍🚀👩‍🚀👨‍⚖️
👩‍⚖️👨‍⚖️👨‍🦳👩‍🦳👱‍♂️👱‍♀️👳‍♂️👳‍♀️👲🧕
"""


N_RES_PAG = 6                                              # Número máximo de resultados que muestra cada página
MAX_ANCHO_ROW = 8                                           # Número máximo de botones Por fila que se muestran // maximo 8
DIR = {"busquedas":"./busquedas/"}                          # Definimos la ruta dónde Guardamos el resultado de las búsquedas
for key in DIR:                                             # Creamos los directorios definidos
    try:
        os.mkdir(key) 
    except:
        pass





usuarios = {}                                          # Diccionario para guardar los datos de los usuarios
numero = 0

#instanciamos al robot
bot = telebot.TeleBot(TELEGRAM_TOKEN)                  # Instanciamos el bot y lo conectamos a las API.
wep_server = Flask(__name__)                          # Creamos el servidor web


"""Gestiona las peticiones de telegram"""
@wep_server.route('/', methods=['POST'])               # Creamos la ruta para el servidor web // Argumentos ('/')= Directorio Raiz  ['POST'] 
def wephook():                                          # Creamos la funcion para el servidor web // Sin argumentos 
    if request.headers.get("content-type") == "application/json":       # 
        json_string = request.stream.read().decode("utf-8") # Leemos el mensaje recibido // Decodifica de bite a un objeto propio de la libreria de telebot
        update = telebot.types.Update.de_json(json_string)  #Variable= Update // Clase dentro de la libreria de Telebot (telebot.types.Update.de_json) 
        bot.process_new_updates([update])                   # Con el objeto Bot y el metodo  process_new_updates, secibe como argumento una lista ([update])
        return "Ok", 200            # Codigo de respuesta, enviando el codigo, parte de la gestion del servidor web


@bot.message_handler(commands=['textohtml'])
def cmd_inicio(message): 
          
    textohtml =  "Hola soy <b>AmasArtec-BOT</b>  " + "\n" # Negrita
    textohtml +=  "Me han creado para asistir las ventas de la tienda de articulos impresos en 3D." + "\n" # Cursiva
    textohtml +=  "Articlos personalizados, los cuales te enviare contenido como: " + "\n" # Subrayado
    textohtml +=  "<code>Videos, Imagenes, Audios, Juegos, Monitoreo y Control</code>" + "\n" #Mono espaciado
    textohtml +=  "<span class='tg-spoiler'>Todo eso y mucho Mas en las siguientes actualizaciones</span> " + "\n"
    textohtml +=  "Estoy en desarrollo, Pronto tendre mas utilidades" + "\n"
    textohtml +=  "Link al proyecto en vivo: " + "<a href='https://miro.com/welcomeonboard/SkcwMDFNamdDRUR1WXk3WHZkOXkzVmtMWkZmQlIxTUdZUXNwTjY4eEtzOHloa2lzNTB1a1hEa3J2Wk9RTDVwY3wzNDU4NzY0NTU1NDI2MTU1NzU5fDI=?share_link_id=922914380401/'>ROBOTO</a> " + "\n"    # Enlace
    
    bot.send_message(message.chat.id, textohtml, parse_mode="html", disable_web_page_preview=True) #parse_mode="html" para que interprete el html y disable_web_page_preview=True para que no muestre la vista previa del enlace

 







#------------------------------------------------Comando Inicial ----------------------------------------------------------------

@bot.message_handler(commands=["start", "inicio", "iniciar" ])    #NEWS - Decoradores son funciones que reciben como parametro de entrada una funcion y devuelven otra funcion.
def cmd_star(message):
    
    bot.reply_to(message, "Hola como andamios?" )   # Responde al mensaje que activa el comando.

    botones = ReplyKeyboardRemove() # Removemos las botoneras al iniciar el bot.
    goma= bot.send_message(message.chat.id , "Hola, Soy el Bot de AmasArtec, pronto estare listo para mas para ofrecerte bienes y servicios" )
    time.sleep(3)

    #bot.delete_message(message.chat.id, goma.message_id)
    bot.edit_message_text ("Un Bot Asistente creado para Mostrarte Articulos de buena calidad", message.chat.id, goma.message_id)
    #bot.send_message(message.chat.id , "Un bot creado para Informar" )
    time.sleep(2)
    bot.send_message(message.chat.id, "Por el momento solo desarrolle los comandos: " + "\n/iniciar" + "\n/ayuda" + "\n/start" + "\n/new" + "\n/data" + "\n/info " + "\n/boom" + "\n/naturalpic" + "\n/area51pic" + "\n/iapic" + "\n/naturalvideo" + "\n/area51video" + "\n/iavideo" +"\n/alta_datos" )  
    time.sleep(1)    
    bot.send_message(message.chat.id, "Vuelve pronto, te espero", reply_markup=botones)
    






#---------------------------------------------------------------------------------------------------------------------------------- 




#------------------------------------------------ Comando atento a los mensajes del usuario ------------------------------------------------

@bot.message_handler(content_types=["text"])    # El bot estara atento a los mensajes de texto que le envie el usuario
def cmd_atencion(message):
    if message.text.starswith("/"):
        bot.send_message(message.chat.id, "Comando no reconocido. Usa /ayuda para ver los comandos disponibles.")
    else:
        bot.send_message(message.chat.id, "Estoy aquí para ayudarte. ¿En qué puedo asistirte hoy?")

























#----------------------------------------------Comando de Juegos------------------------------------------------------------------ 
@bot.message_handler(commands=['jugar'])
def cmd_jugar(message):
    numero = randint(1,10)
    cid = message.chat.id
    usuarios[cid] = numero # esto permite al iniciar el juego que los usuarios  tengan una partida individal para que lo datos no se sobre escriban lo que podria generar errores
    botones = ReplyKeyboardMarkup(input_field_placeholder= "Pulsa un botón")  #Otro argumento de clase (ReplyKeyboardMarkup) es : row_width = al ancho de la fila(Max=12 y Min=1) , que por defecto es 3. Este se aplica solo al metodo (.add)
    botones.add('1', '2', '3', '4', '5', '6', '7', '8', '9', '10')     
    
    """row_width = 5"""
    
    """  # Le afecta solo al metodo ".add"
    botones.row('1')
    botones.row('2', '3')
    botones.row('4', '5', '6')
    botones.row('7', '8', '9', '10')
    """
    msg = bot.send_message(message.chat.id, "Adivina el número entre 1 y 10", reply_markup=botones)
    
    # registramos la respuesta en la función indicada
    bot.register_next_step_handler(msg, comprobar_numero) # Registro la respuesta en la funcion "Comprobar_numero"


def comprobar_numero(message):
    cid = message.chat.id
    if not message.text.isdigit():
        msg = bot.send_message(message.chat.id, "ERROR: Introduce un número")
        bot. register_next_step_handler(msg, comprobar_numero)
    else:
        n = int(message.text)
        if n < 1 or n > 10:                         # Siempre despues de los 2 puntos (:) se indenta!!!!!!!
            msg = bot.send_message(message.chat.id, "ERROR: Número fuera de rango") 
            bot.register_next_step_handler(msg, comprobar_numero)
        else:
            if n == usuarios[cid]:
                markup = ReplyKeyboardRemove()
                bot. reply_to(message, " ¡¡¡ Enhorabuena, has acertado !!! ", reply_markup=markup)
                return                                                              #Que hace este Return? Como funciona, para que sirve?????
            elif n > usuarios[cid]:
                msg = bot.reply_to(message, "Pista: es MENOR")
                bot. register_next_step_handler(msg, comprobar_numero)
            else:
                msg = bot.reply_to(message, "Pista: es Mayor")
                bot. register_next_step_handler(msg, comprobar_numero)
                
       

#----------------------------------------------------------------------------------------------------------------------------------









#---------------------------------------------------------------------------------------------------------------------------------- 





#----------------------------------------------------------------------------------------------------------------------------------- 









#----------------------------------------Comandos Generales-----------------------------------------------------------------------




@bot.message_handler(commands=['data'])
def cmd_data(message):
    documento = open("./data/libros/Manual Aire Acondicionado.pdf", "rb")
    bot.send_document(message.chat.id, documento ,caption="Manual Aire Acondicionado")


    
    
@bot.message_handler(commands=['info'])
def cmd_info(message):
    bot.send_message(message.chat.id, "https://python-telegram-bot.readthedocs.io/en/stable/")
    
@bot.message_handler(commands=['new'])
def cmd_new(message):
    bot.send_message(message.chat.id, "https://python-telegram-bot.readthedocs.io/en/stable/")
    
@bot.message_handler(commands=['ayuda'])
def cmd_ayuda(message):
    bot.send_message(message.chat.id, "https://python-telegram-bot.readthedocs.io/en/stable/")   



 #----------------------------------------------------------------------------------------------------------------







































#----------------------------------------Tomar datos--------------------------------------------------------- 
"""
Comandos para la toma de datos del usuarios, Estos datos seran utilizados luego como variables para interactuar con el sistema.
ya sea para agendar una cita, para hacer un pedido, 

"""



@bot.message_handler(commands=["alta"])
def alta(message):
#Se le pide al usuario el nombre.
    botones = ForceReply()                                                                     #Se cita la respuesta/ Mensaje
    msg = bot.send_message(message.chat.id,"Cual es tu nombre?", reply_markup= botones) #Se le muestra al usuario la pregunta.
    bot.register_next_step_handler(msg, preguntar_edad)                                 #Se le envia la respuesta de la funcion (preguntar_edad) a la funcion (preguntar_edad)

def preguntar_edad(message):    
    usuarios[message.chat.id] = {}                                   # Guardamos el dato en el diccionario Global y utilizamos como "Clave" el "message.chat.id" que es un codigo unico para cada usuario luego dentro de la "clave", creamos un diccionario vacio / Tendremos un dicionario vacio propio del usuario que esta utilizando el comando alta.
    usuarios[message.chat.id]["nombre"] = message.text               # Se almacena el nombre del usuario en el diccionario al conestar la pregunta "Cual es tu nombre?"
    botones = ForceReply()                                           # Se cita la respuesta.
    msg = bot.send_message(message.chat.id,"Cual es tu Edad?", reply_markup= botones) # Se le pide la edad al usuario.
    bot.register_next_step_handler(msg, preguntar_sexo)                                # Se le envia la respuesta de la funcion (preguntar_sexo) a la funcion (preguntar_sexo)

def preguntar_sexo(message):        # En esta funcion el Objeto (message) contiene la respuesta de la funcion anterior.
    if not message.text.isdigit():  # Aca se maneja la respuesta, esto contiene la respuesta de la funcion anterior y se validad si la edad es un numero.
        botones = ForceReply()      # Se cita la respuesta informando del error.
        msg = bot.send_message(message.chat.id,"Error: Debes indicar un numero. \n¿Cuantos años tienes?", reply_markup = botones) # Informamos del error
        bot.register_next_step_handler(msg, preguntar_sexo) # Se le envia la respuesta de la funcion (preguntar_sexo) a la funcion (preguntar_sexo) otra vez.
    else:                                                   # En caso de que haya introducido la edad correctamente.
        usuarios[message.chat.id]["edad"] = int(message.text) # Como ya sabemos que la respuesta indroducida es un "string" que contiene un numero, lo convertimos a un valor de tipo entero (int)
        botones = ReplyKeyboardMarkup (one_time_keyboard=True, input_field_placeholder = "Elige una Opcion", resize_keyboard=True) # Configuraion de la botonera
        botones.add ("Masculino","Femenino")                                                                                            # Se le agrega los botones a la botonera, en este caso 2 botones masculino y femenino.
        msg = bot.send_message(message.chat.id,"Cual es tu Genero?", reply_markup= botones) # Se le pide el sexo al usuario.
        bot.register_next_step_handler(msg, preguntar_genero)                       # Introduce la respuesta de la funcion (Preguntar_sexo) y la lleva a la funcion (guardar_datos_usuarios)

def preguntar_genero(message):                                                      # Esta funcio Recibe la respuesta del usuario y la valida
    if message.text != "Masculino" and message.text != "Femenino":
        msg = bot.send_message(message.chat.id,"ERROR: Genero invalido . \n Debes elegir una opcion.")
        bot.register_next_step_handler(msg, preguntar_genero)
    else:
        usuarios[message.chat.id]["genero"]= message.text 
        texto = "<b>Datos Introducidos: </b>\n" 
        texto += f"<b>Nombre: </b>{usuarios[message.chat.id]['nombre']} \n"
        texto += f"<b>Edad: </b>{usuarios[message.chat.id]['edad']} \n"
        texto += f"<b>Genero: </b>{usuarios[message.chat.id]['genero']} \n"
        botones = ReplyKeyboardRemove() # Removemos la botonera.
        bot.send_message(message.chat.id, texto, parse_mode="html", reply_markup= botones)
        print(usuarios)
        #del usuarios[message.chat.id]  # Eliminael diccionario en casos de tener contener mucha informacion pesada.
        
        
        # Save to Google Sheets
        if save_to_sheets(usuarios[message.chat.id]):
            texto += "\n✅ Datos guardados correctamente"
        else:
            texto += "\n❌ Error al guardar los datos"
            
        bot.send_message(message.chat.id, texto, parse_mode="html", reply_markup= botones)
        print(usuarios)


# Google Sheets API configuration
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
SPREADSHEET_ID = 'your_spreadsheet_id_here'  # Get this from your Google Sheet URL
RANGE_NAME = 'Sheet1!A:D'  # Adjust based on your sheet name and desired range

def get_google_sheets_service():
    """Gets Google Sheets API service"""
    creds = None
    try:
        with open('token.json', 'r') as token:
            creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    except FileNotFoundError:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    
    try:
        service = build('sheets', 'v4', credentials=creds)
        return service
    except HttpError as error:
        print(f"An error occurred: {error}")
        return None

def save_to_sheets(user_data):
    """Saves user data to Google Sheets"""
    try:
        service = get_google_sheets_service()
        if not service:
            return False
            
        # Prepare the data
        values = [[
            user_data.get('nombre', ''),
            user_data.get('edad', ''),
            user_data.get('genero', ''),
            time.strftime('%Y-%m-%d %H:%M:%S')  # Timestamp
        ]]
        
        body = {'values': values}
        
        # Append the data to the sheet
        result = service.spreadsheets().values().append(
            spreadsheetId=SPREADSHEET_ID,
            range=RANGE_NAME,
            valueInputOption='RAW',
            insertDataOption='INSERT_ROWS',
            body=body
        ).execute()
        
        return True
    except HttpError as error:
        print(f"An error occurred: {error}")
        return False

#----------------------------------------------------------------------------------------------------------------



























































 #----------------------------------------Comandos Encuestas---------------------------------------------------------  
"""
Estos comandos Getinan a los clientes montandoles imagenes, videos, de los productos.

>.

"""


@bot.message_handler(commands=["ver_ofertas"])
def cmd_pedido(message):
    
    botones = ForceReply
    msg_oferta = bot.send_message(message.chat.id,"<b>Oferta 1:</b> 20% de Descuento en zapatos"+"\n"
                                    "<b>Oferta 2:</b> 80% de Descuento en su segunda compra" + "\n"
                                     "<b>Oferta 3:</b> 3x2 En su Primera compra de Jabones" + "\n"
                                    "<b>Oferta 4:</b> Ultima Unidad, Juego de jenga Borracho" + "\n"
                                    "<b><b>Oferta 5:</b> Pronto tendre mas Ofertas</b>" + "\n",
                                     parse_mode="html", reply_markup= botones)
    time.sleep(6)
    botones = ReplyKeyboardMarkup (one_time_keyboard=True, input_field_placeholder = "Elige una oferta", resize_keyboard=True)
    botones.add("Oferta 1", "Oferta 2", "Oferta 3", "Oferta 4", "Oferta 5", "Cancerlar" )        
    oferta_elegida = bot.send_message(message.chat.id, "Cual eliges?")

    bot.register_next_step_handler(oferta_elegida, pregunta_nombre)



def pregunta_nombre(message):
    if message.text == "Cancelar":
        bot.send_message(message.chat.id, "Bueno, si cambias de opinión, aquí estaré. ¡Hasta pronto!👋👋👋") 
        pass
    else:
        murkup = ForceReply()
        pregunta_nombre = bot.send_message(message.chat.id,"¿Cual es tu nombre?", reply_markup= murkup)
        
        bot.register_next_step_handler(pregunta_nombre,preguntar_direccion)

def preguntar_direccion(message):
    if not message.text:
        msg= bot.send_message(message.chat.id, "Por Favor introduzca su Nombre.") 
        bot.register_next_step_handler(msg, preguntar_direccion)

    else:

        markup = ForceReply()
        msg = bot.send_message(message.chat.id,"¿Cual es tu nombre?", reply_markup= markup)
        bot.register_next_step_handler(msg, pregunta_edad)



#-----------------------------------------------------------------------------------------------------------------------------------  






































#---------------------------------------------------------Comandos en desarrollo--------------------------------------------------------------------------  
"""
Este comando Desarrolla una historia, una aventura que te dejara pensando, futuros pasadisos que te enseñaran cosas. 
Variaciones del mismo, dependiendo del usuario.

"""

@bot.message_handler(commands=['test']) 
def cmd_test1(message):
    
        var_botones = ReplyKeyboardRemove()
        bot.send_message(message.chat.id, "Saludos, explorador del ser interior. Soy Thonny, tu guía en el viaje de autoconocimiento. "
                                            "En este rincón del ciberespacio, desentrañaremos los secretos de tus intereses y gustos. "
                                            "¿Listo para adentrarte en los misterios de tu propia mente?"
                                            "<b>¡Bienvenido al Test de Intereses y Gustos!</b>"+ "\n"
                                            "Dale rienda suelta a tus elecciones, porque aquí empieza la aventura de descubrirte a ti mismo."
                                            "��🔍🌠", parse_mode="html", reply_markup= var_botones)
        time.sleep(5)
        var_botones = ReplyKeyboardMarkup (one_time_keyboard=True,input_field_placeholder="Pulsa un boton", resize_keyboard=True )
        var_botones.add("Claro que YES.😉👍", "Nah, Aburrido👎🙃.") 
        desicion_acceso = bot.send_message(message.chat.id,"¿Te gusta la idea?", reply_markup= var_botones)
        
        bot.register_next_step_handler(desicion_acceso, pregunta_nombre) #Con esta funcion desarrolas el siguiente paso que el bot va hacer.
    
def pregunta_nombre(message):
    if message.text == "Nah, la verdad no me cuadra👎🙃.":       
        bot.send_message(message.chat.id, "Bueno, si cambias de opinión, aquí estaré. ¡Hasta pronto!👋👋👋") 
        pass

    else:
        markup = ForceReply()
        msg = bot.send_message(message.chat.id,"¿Cual es tu nombre?", reply_markup= markup)
        bot.register_next_step_handler(msg, pregunta_edad)
    
    
    
                                         
def pregunta_edad(message):
    usuarios[message.chat.id] = {}
    usuarios[message.chat.id]["nombre"] = message.text 
    markup = ForceReply()
    msg = bot.send_message(message.chat.id,"¿Cuantos años tienes?", reply_markup= markup)
    bot.register_next_step_handler(msg, pregunta_genero)
    
def pregunta_genero(message):
    if not message.text.isdigit():       
        markup = ForceReply()
        msg = bot.send_message(message.chat.id,"ERROR: Debes introducir un numero. \n ¿Cuantos años tienes?")
        bot.register_next_step_handler(msg, pregunta_genero)
    else:
        usuarios[message.chat.id]["edad"]= int(message.text)
        markup = ReplyKeyboardMarkup (one_time_keyboard=True,input_field_placeholder="Pulsa un boton", resize_keyboard=True )
        markup.add("Hombre", "Mujer") 
        msg = bot.send_message(message.chat.id,"¿Cual es tu genero?", reply_markup= markup)
        bot.register_next_step_handler(msg, guarda_datos_test)
        
def guarda_datos_test(message):        
    if message.text != "Hombre" and message.text != "Mujer":
        msg = bot.send_message(message.chat.id,"ERROR: Debes pulsar un boton  o Escribir: Hombre o Mujer")
        bot.register_next_step_handler(msg, guarda_datos_test)
    else:
        usuarios[message.chat.id]["genero"]= message.text 
        texto = "<b>Datos Introducidos: </b>\n" 
        texto += f"<b>Nombre: </b>{usuarios[message.chat.id]['nombre']} \n"
        texto += f"<b>Edad: </b>{usuarios[message.chat.id]['edad']} \n"
        texto += f"<b>Genero: </b>{usuarios[message.chat.id]['genero']} \n"
        markup = ReplyKeyboardRemove()
        print(usuarios)
        bot.send_message(message.chat.id, texto , parse_mode="html" , reply_markup= markup)
        #del usuarios[message.chat.id]                                  #Borra los datos recolectado de los usuarios
                





     
 #----------------------------------------------------------------------------------------------------------------  
    



























#-----------------------------------------------------------Comandos Documentos. Tipo MMA ---------------------------------------------------------    
"""
En este modulo gestiona la ineraccion con los archivos.
Envios de PDF, Excel >.
"""
#------------------------------------------------------------------------------------------------------------------------------------------------    












    
 #--------------------------------------------------------------Comandos Imagenes. Tipo MMI ---------------------------------------------------------    
"""
Aca falta desarrollar una forma de que el usuario pueda elegir la el archivo a la vez que se le muestran botones con el objetivo de
mostrar imagenes de productos a los clientes.

    Ejemplo: Catalogo interactivo.

"""



@bot.message_handler(commands=['naturalpic'])
def cmd_natural_imagen(message):
    pic = open("./imagenes/Naturaleza/Planeta (5).png", "rb")  # cargar la imagen en formato binario desdes la ruta especificada del proyecto.
    bot.send_photo(message.chat.id, pic, caption="Planeta Tierra") # caption es el texto que acompaña la imagen
    pic.close()  # ¡Importante cerrar el archivo después de usarlo, porque si no se cierra puede generar errores!

    
@bot.message_handler(commands=['area51pic'])
def cmd_area51_imagen(message):
    pic = open("./imagenes/Area51/uap (4).png", "rb")  # Corregir la extensión del archivo   
    bot.send_photo(message.chat.id, pic, caption="Confidencial") # caption es el texto que acompaña la imagen
    pic.close()  # ¡Importante cerrar el archivo después de usarlo!
    
@bot.message_handler(commands=['iapic'])
def cmd_ia_imagenes(message):
    pic = open("./imagenes/IA/iapic (3).jpg", "rb")  # Corregir la extensión del archivo   
    bot.send_photo(message.chat.id, pic, caption="Inteligencia Artificial") # caption es el texto que acompaña la imagen
    pic.close()  # ¡Importante cerrar el archivo después de usarlo!
    
 #----------------------------------------------------------------------------------------------------------------
 
 
 
 
 
 
 
 











 
 
    
 #----------------------------------------Comandos Videos Tipo MMV ---------------------------------------------------------    
    
@bot.message_handler(commands=['naturalvideo'])
def cmd_natural_video(message):
    bot.send_chat_action(message.chat.id, "upload_video") # Enviar el "chat action" de "subiendo video"
    video = open("./imagenes/Naturaleza/Planeta (5).png", "rb") 
    bot.send_video(message.chat.id, video, caption="Planeta Tierra")
    video.close()  
    
@bot.message_handler(commands=['area51video'])
def cmd_area51_video(message):
    bot.send_chat_action(message.chat.id, "upload_video") # Enviar el "chat action" de "subiendo video"
    video = open("./video/Area51/uap (4).mp4", "rb")     
    bot.send_video(message.chat.id, video, caption="Video Confidencial") 
    video.close()  
    
@bot.message_handler(commands=['iavideo'])
def cmd_ia_video(message):
    bot.send_chat_action(message.chat.id, "upload_video") # Enviar el "chat action" de "subiendo video"
    video = open("./video/IA/iavideo (3).jpg", "rb")    
    bot.send_video(message.chat.id, video, caption="Inteligencia Artificial") 
    video.close()      
#------------------------------------------------------------------------------------------------------------------------













#------------------------------------------------------Botones Inline----------------------------------------------------------------------------




@bot.message_handler(commands=['botones'])                          #No te olvides que el decorador comienza con "@"
def cmd_botones(message):
    markup = InlineKeyboardMarkup(row_width= 2)                 #Numero de botones en cada fila(3 por defecto)
    b1 = InlineKeyboardButton("Aprende Programacion", url="https://www.w3schools.com/" )
    b2 = InlineKeyboardButton("Crea tu propio Cerebro Virtual", url="https://obsidian.md/" ) 
    b3 = InlineKeyboardButton("Crea Bots Inteligentes", url="https://botpress.com/" ) 
    b4 = InlineKeyboardButton("Proyecta tus Ideas en una pisarra virtual", url="https://miro.com/" ) 
    b5 = InlineKeyboardButton("Crea tus propios Webhooks", url="https://ngrok.com/" )
    cerrar = InlineKeyboardButton("Cerrar", callback_data="cerrar" )
    markup.add(b1, b2, b3, b4, b5, cerrar)
    bot.send_message(message.chat.id, "Mis canales Favoritos", reply_markup= markup)


@bot.callback_query_handler(func= lambda x: True) #Para controlar la respuesta de un boton con un decorador (Funcion que siempre devuelva True) Funcion Lambda
def respuesta_botones_inline(call): # Reaccionar a los botones que tienen Callback data.
    cid = call.from_user.id    # En (cid) se encuentra el "chatID del mensaje" esta en el objeto (call) se encuentra en elatributo .from_user y en el atributo .id
    mid = call.message.id       # En (mid) se encuentra el "messageID"
    if call.data   == "cerrar":             # En el Objeto (call) se encuentra mucha informacion, y vamos acceder a ella con el atriburo .data
        bot.delete_message(cid, mid)        #Este accion elimina la botonera que muestra "Paginas favoritas"

#------------------------------------------------------------------------------------------------------------------------




















#-------------------------------------------------------Buscador en google-----------------------------------------------------------------
"""Al recibir el mensaje el usuario no escribe nada despues del comando: /buscar al pasar por: texto_buscar = " ".join(message.text.split()[1:]) Devolvea una lista vacia = False   """


@bot.message_handler(commands=['buscar'])           # No te olvides que el decorador comienza con "@"
def cmd_buscar(message):
    """Realiza una busqueda en Google y devuelve una lista de listas de los resultados con la siguiente estructura[ [], [], [] ] // [ [titulo, url], [titulo, url], [titulo, url] ] """
    texto_buscar = " ".join(message.text.split()[1:])              # Separados por espacios (" ") El mensage de texto que contiene la data ("cerrar")  Separa las palabras en una lista .split y que quiero desde el elemnto 1 hasta el final [1:]
    if not texto_buscar:                                         # Aca se verifica si hay parametros y /buscar no trae nada, arrojara False por lo tanto se debe controlar que quieres que pase si no ha escrito la busqueda.
        
        texto = 'debes Intrducir una Busqueda.\n'           
        texto+= 'Ejemplo: \n'
        texto+= f'<code>{message.text} Perro verde </code>'
        bot.send_message(message.chat.id, texto, parse_mode='html')
        return 1                                                   # Devolvemos ( 1 ) para indicar un "ERROR".
    else:
        print(f'Buscando en Google: "{texto_buscar}"')
        url = f'https://www.google.es/search?q={texto_buscar.replace(" ", "+")}&num=100'    #Formatear el texto para la introduccion de variables// Cambiar el texto para quitarle los espacios {texto_buscar.replace(" ", "+")} he introducir un ( + )

        user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.51 Safari/537.36"
        headers = {"user-agent": user_agent}                        # Se definen los headers
        res = requests.get(url, headers=headers, timeout=10)        # Se hace la peticion con request
        if res.status_code != 200:                                  # Se controla si la preticion se hizo correctamente. // Si el código de respuesta es distinto a 200 entonces se ha producido un error
            print(f'ERROR al buscar: {res.status_code} {res.reason}')
            bot.send_message(message.chat.id, "Se ha producido un error. Inténtalo más tarde")    # Imprimo el código de respuesta y la razón
            return 1                                                # función devuelve uno indicándonos que se ha producido un error
        
        else:                                                       # En caso contrario Si la petición fue correcta
            soup = BeautifulSoup(res.text, "html.parser")           # Creamos la sopa, >.
            elementos = soup.find_all("div", class_="g")            # Scrapeo / Obtenemos un lista de los objetos que nos interesan
            lista = []                                              # Creamos una lista introduciendo los elementos que me interesa es scrapear
            for elemento in elementos:                              # Corremos los elementos con un for
                try:
                    titulo = elemento.find("h3").text                 #Titulo del elemento que nos interesa
                    url = elemento.find("a").attrs.get("href")          # url que esta en la Etiqueta ("a") atributo ("href")
                    if not url.startswith("http"):                      # Si el texto no comienza con "html"
                        url = "https://google.es" + url                 # Añade "https://google.es" al prinsipio de la URL
                    if [titulo, url] in lista:                          # Se controlan elementos repetidos, Si el título y lo URL están en la lista pasa al siguiente ciclo "Continue"
                        continue
                    lista.append([titulo, url])                         # En caso contrario añadimos una lista Que contiene el título y la url
                except:                                                 # Todo eso metido en un try: except:
                    continue                                            # lo tanto si el elemento que estamos comprobando no tiene Título O URL Mediante el "except" pasa el siguiente ciclo
            print(lista)                                                # Imprimimos la lista en la terminal para observarla
    mostrar_pagina(lista,message.chat.id)


def mostrar_pagina(lista, cid, pag=0, mid= None):  
    markup=InlineKeyboardMarkup()                       # Creamos la botonera 
    b_anterior= InlineKeyboardButton("<_", callback_data="anterior")
    b_cerrar= InlineKeyboardButton("X", callback_data="cerrar")
    b_siguiente= InlineKeyboardButton("_>", callback_data="Siguiente")
    inicio = pag*N_RES_PAG
    fin = pag*N_RES_PAG+N_RES_PAG
    markup.row(b_anterior, b_cerrar, b_siguiente )
    mensaje=f'<i> Resultados {inicio+1}-{fin} de {len(lista)}</i> \n\n'
    n= 1
    for item in lista[inicio:fin]:
        mensaje+= f'<b>{n}</b> <a href="{item[1]}">{item[0]}</a> \n'
        n+= 1
    if mid:
        bot.edit_message_text(mensaje, cid, reply_markup= markup, parse_mode="html", disable_web_page_preview= True)
    else:
        bot.send_message(cid, mensaje, reply_markup= markup, parse_mode="html", disable_web_page_preview= True)









#------------------------------------------------------------------------------------------------------------------------


   
#----------------------------------------Comandos Experimentales---------------------------------------------------------   
""" Ejemplo de mensages que se borran para dejar entrar al otro."""

@bot.message_handler(commands=['boom'])
def cmd_boom(message):        
    bot.delete_message(message.chat.id, message.message_id)
    t = bot.send_message(message.chat.id, "El dispositivo se auto destruira en 5 segundos")
    time.sleep(1)
    bot.delete_message(message.chat.id, t.message_id)
    r = bot.send_message(message.chat.id, "4")
    time.sleep(1)
    bot.delete_message(message.chat.id, r.message_id)
    e = bot.send_message(message.chat.id, "3")
    time.sleep(1)
    bot.delete_message(message.chat.id, e.message_id)
    w = bot.send_message(message.chat.id, "2")
    time.sleep(1)
    bot.delete_message(message.chat.id, w.message_id)
    q = bot.send_message(message.chat.id, "1")
    time.sleep(1)
    bot.delete_message(message.chat.id, q.message_id)
    bot.send_message(message.chat.id, "Boom") 

 #----------------------------------------------------------------------------------------------------------------








































 #------------------------------------"Gestiona los mensajes de texto recibidos, Que no sea comando."-----------------------------------
"""
@bot.message_handler(content_types=["text"])
def bot_mensajes_texto(message):   
    if message.text.startswith("/"):    
        bot.send_message(message.chat.id, "Comando no encontrado")
    else:
        bot.send_message(message.chat.id, " <b>Heeey, que onda, Hablas con el Bot Asistente de AmasArtec. </b> ", parse_mode="html")
        welcometext = bot.send_message(message.chat.id, "<b> En este momento estoy en plena contruccion. </b>", parse_mode="html") # (x=) al mensaje enviado por el bot, le asignamos un id para poder editar el mensaje.
        time.sleep(2)
        bot.edit_message_text("<b> Si tienes alguna sugerencia, o preguntas.. contactanos.!!</b>", message.chat.id, welcometext.message_id, parse_mode="html")      #Editamos el mensaje enviado por el bot.
        bot.send_message(idamtbot, "Esto se pone mejor") # Esta lineda de codigo envia un mensaje al canal de impreciones 3D
        print(message.chat.id)
#---------------------------------- -------------------------------------------------------------        
"""






















# MAIN------------------------------------------------------------------------ 
        
"""def recibe_mensajes():    
    bot.infinity_polling()



if __name__ == "__main__":
    bot.set_my_commands([
        telebot.types.BotCommand("/iniciar", "Inicia el Bot"),
        telebot.types.BotCommand("/boom", "Auto Destruccion"),
    ""])
    print('Iniciando Bot')
    segundo_plano_hilo_bot= threading.Thread(name="segundo_plano", target= recibe_mensajes)
    segundo_plano_hilo_bot.start()  
    print('Bot iniciado')
    bot.send_message(5483773059, "Estoy de vuelta")
"""

if __name__ == "__main__":
    bot.set_my_commands([
        telebot.types.BotCommand("/iniciar", "Inicia el Bot"),
        telebot.types.BotCommand("/boom", "Auto Destruccion"),
    ""])
    print("Thonny ha iniciado")
    bot.remove_webhook()                                  # Eliminamos el Webhook en caso de que querramos hacer pruebas con el servidor web
    #bot.infinity_polling()                                # Con esto, le decimos al bot que siga funcionando incluso si encuentra algún fallo.
    time.sleep(1)                                         # Esperamos 1 segundo
    conf.get_default().config_path = "./config/ngrok.yml" # Configuramos el archivo de configuración de ngrok
    conf.get_default().region = "sa"                      # Configuramos la región de ngrok
    ngrok.set_auth_token(NGROK_TOKEN)                     # Configuramos el token de autenticación de ngrok
    ngrok_tunel = ngrok.connect(5000, bind_tls=True)      # Creamos el túnel de conexión https // Que conecte el servdor local con una URL Publica
    ngrok_url = ngrok_tunel.public_url                    # Obtenemos la URL pública del túnel
    print (f"URL del servidor: {ngrok_url}")              # Imprimimos la URL del servidor
    bot.remove_webhook()                                  # Eliminamos el Webhook que se halla establecido antes.
    time.sleep(1)                                         # Esperamos 1 segundo para evitar Error.
    bot.set_webhook(url=ngrok_url)                        # Definimos el Webhook // con el objeto bot metodo (.set_webhook) Argumento URL Publica (url=ngrok_url)   
    wep_server.run(host="0.0.0.0", port=5000)             # Ejecutamos el servidor web de prueba
    serve(wep_server, host="0.0.0.0", port=5000)          # Ejecutamos el servidor web de desarrollo en un entorno de produccion // serve() pide argumentos, 
    