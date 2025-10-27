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
import re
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
import csv




""" ejemplo de todos los emojis    
🌌🔍🌠😀❤️ 🧡 💛 💚 💙🥺 🥴 😷 🤯 🤬🤖🌐🦾🤖🔌🧠🌌👽🌠👽👾🛸🚀👽🦾🤖🔌🤫 🤗 🙃 😏 🥰🤐 😇 😋 😜 🤓😍😘😗😙😚😎🤓😇🥰😋
😂🤣😅😆😹😊☺️😌😉🙂🤗🤔🤨😐😑😏😒😓😔😕🙃🤑😲🙁😖😞😟😤😢😭😩🥺😨😧😦😮😯😪😴😷🤒🤕🤢🤮🤧🥵🥶🥴😵🤯🤠🥳🥺🥰🥲😺😸😹😻
😼😽🙀😿😾🤢👍👎👏🙌🤝🙏✊🤞🤟🤘🤙👋🤚👌👈👉👆👇☝️✋👊🤛🤜👏🙌🤲✌️🤞🤟🤘👍👎👆👇☝️✋🤚🖐️🖖👋🤏✊👊✍️👐🤲🤝💪🦾🦿🦵🦶🦻
🦷🦴👂👁️‍🗨️👁️‍🔬👁️‍🗨️👄👅👁️‍🔬👁️‍🗨️👁️‍🔬👃👀👁️‍🗨️👁️‍🔬  👶👦👧🧑👨👩👱‍♂️👱‍♀️🧔👴👵👨‍⚕️👩‍⚕️👨‍🎓👩‍🎓👨‍🏫👩‍🏫👨‍⚖️👩‍⚖️👨‍🌾👩‍🌾👨‍🍳👩‍🍳👨‍🔧👩‍🔧👨‍🏭👩‍🏭👨‍💼👩‍💼👨‍🔬👩‍🔬👨‍🎨👩‍🎨👨‍🚒👩‍🚒👨‍✈️👩‍✈️👨‍🚀👩‍🚀👨‍⚖️
👩‍⚖️👨‍⚖️👨‍🦳👩‍🦳👱‍♂️👱‍♀️👳‍♂️👳‍♀️👲🧕
"""


N_RES_PAG = 6                                               # Número máximo de resultados que muestra cada página
MAX_ANCHO_ROW = 8                                           # Número máximo de botones Por fila que se muestran // maximo 8
DIR = {"busquedas":"./busquedas/", "datos_servicios":"./datos_servicios/"}                          # Definimos la ruta dónde Guardamos el resultado de las búsquedas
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
        return "Ok", 200                                    # Codigo de respuesta, enviando el codigo, parte de la gestion del servidor web








@bot.message_handler(commands=["start", "inicio", "iniciar" ])    #NEWS - Decoradores son funciones que reciben como parametro de entrada una funcion y devuelven otra funcion.
def cmd_star(message):
    
    bot.reply_to(message, "Hola como andamios?" )   # Responde al mensaje que activa el comando.
    print(message.chat.id)                            # Muestra en consola el ID del chat.

    botones = ReplyKeyboardRemove() # Removemos las botoneras al iniciar el bot.
    bot.send_message(message.chat.id , "Hola, Soy el Bot de AddSolution, " )

    bot.send_message(message.chat.id , "Un Bot Asistente creado para Encontrar la solucion a tus problemas" )

    bot.send_message(message.chat.id, "Prodras navegar por los siguientes comandos: " + "\n/iniciar" + "\n/Solicitar_servicio" + "\n/ayuda" + "\n/new" + "\n/data" + "\n/info " + "\n/boom" + "\n/naturalpic" + "\n/area51pic" + "\n/iapic" + "\n/naturalvideo" + "\n/area51video" + "\n/iavideo" +"\n/alta_datos" + "\n/textohtml"  )
    time.sleep(1)
    bot.send_message(message.chat.id, "Estoy listo para ayudarte", reply_markup=botones)







#--------------------------------------------------------------------------------------------------------------------------------------------------------------







#-------------------------------------------------------Comando que muestra texto formmateado--------------------------------------------------------------------------- 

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

 






#------------------------------------------------ Comando atento a los mensajes del usuario ------------------------------------------------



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







































#----------------------------------------Tomar datos Servicios--------------------------------------------------------- 
"""
Comandos para la toma de datos del usuarios, Estos datos seran utilizados luego como variables para interactuar con el sistema.
ya sea para agendar una cita, para hacer un pedido, 

"""



@bot.message_handler(commands=["Solicitar_Electricista"])
def Solicitar_Electricista(message):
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
        usuarios[message.chat.id]["genero"] = message.text
        # Continuar con la toma de datos: pedir zona
        zonas = ["ZONA NORTE", "ZONA OESTE", "ZONA SUR", "CABA (CAPITAL FEDERAL)"]
        botones = ReplyKeyboardMarkup(one_time_keyboard=True, input_field_placeholder="Elige una zona", resize_keyboard=True)
        for zona in zonas:
            botones.add(zona)
        msg = bot.send_message(message.chat.id, "¿En qué zona se encuentra el lugar donde prestaremos el servicio?", reply_markup=botones)
        bot.register_next_step_handler(msg, preguntar_zona)


def preguntar_zona(message):
    zona = message.text
    usuarios[message.chat.id]["zona"] = zona
    # Continuar con la toma de datos: pedir dirección específica
    markup = ForceReply()
    msg = bot.send_message(message.chat.id, f"¿Cuál es la dirección exacta en {zona} donde prestaremos el servicio?", reply_markup=markup)
    bot.register_next_step_handler(msg, preguntar_direccion_alta)

def preguntar_direccion_alta(message):
    usuarios[message.chat.id]["direccion"] = message.text or ""
    # Preguntar categoría de servicio eléctrico
    categorias = [
        "REPARACIONES ELÉCTRICAS",
        "INSTALACIONES NUEVAS",
        "EMERGENCIAS ELÉCTRICAS",
        "ACTUALIZACIONES Y MODERNIZACIÓN",
        "ESPECIALIZADOS POR ÁREA",
        "OTROS SERVICIOS"
    ]
    botones = ReplyKeyboardMarkup(one_time_keyboard=True, input_field_placeholder="Elige una categoría", resize_keyboard=True)
    # Añadir en filas de 1-2
    for i in range(0, len(categorias), 2):
        botones.row(*categorias[i:i+2])
    msg = bot.send_message(message.chat.id, "¿Qué categoría de servicio eléctrico necesitas?", reply_markup=botones)
    bot.register_next_step_handler(msg, preguntar_categoria)


def preguntar_categoria(message):
    categoria = message.text
    usuarios[message.chat.id]["categoria"] = categoria
    usuarios[message.chat.id]["servicio"] = "Electricista"  # Siempre Electricista

    subcategorias = {
        "REPARACIONES ELÉCTRICAS": [
            "Fallas en tomacorrientes: No tiene corriente, Chispa al conectar, Está suelto o flojo, Quemado o oscurecido",
            "Problemas con interruptores: No enciende la luz, Hace ruido (zumbido), Está caliente al tacto, Funciona intermitentemente",
            "Fallos en iluminación: Lámpara no enciende, Focos se queman frecuentemente, Luz parpadea, Dimmers no funcionan",
            "Tablero eléctrico: Disyuntor salta constantemente, Breaker no funciona, Ruidos en el tablero, Quemaduras visibles"
        ],
        "INSTALACIONES NUEVAS": [
            "Instalación de tomacorrientes: Punto adicional en habitación, Tomas especiales (220V), Tomas para aire acondicionado, Tomas para cocina",
            "Instalación de interruptores: Nuevo punto de luz, Interruptor doble/triple, Interruptor con dimmer, Interruptor inteligente",
            "Circuitos nuevos: Circuito exclusivo para cocina, Circuito para baño, Circuito para lavadero, Circuito para oficina"
        ],
        "EMERGENCIAS ELÉCTRICAS": [
            "Cortes de energía: Casa sin luz total, Parte de la casa sin luz, Luz intermitente en toda la casa",
            "Cortocircuitos: Olor a quemado, Chispas visibles, Humo de instalaciones, Disyuntor no rearma",
            "Riesgos eléctricos: Cableado expuesto, Agua en instalaciones, Equipos electrodomésticos quemados, Calentamiento en paredes"
        ],
        "ACTUALIZACIONES Y MODERNIZACIÓN": [
            "Actualización de tablero: Cambio de fusibles a breakers, Instalación de disyuntor diferencial, Tablero modular moderno, Protección contra rayos",
            "Cableado nuevo: Reemplazo de cableado antiguo, Cableado para renovación, Instalación a nueva norma, Cableado subterráneo",
            "Sistemas inteligentes: Domótica básica, Interruptores programables, Control por app, Automatización residencial"
        ],
        "ESPECIALIZADOS POR ÁREA": [
            "Cocina: Instalación para horno eléctrico, Tomas para electrodomésticos, Iluminación bajo muebles, Campana extractora",
            "Baños: Tomas especiales IP44, Calefones termotanques, Iluminación espejo, Extractores de aire",
            "Exteriores: Iluminación jardín, Tomas exteriores, Sistemas de riego, Pérgolas y quinchos",
            "Oficina/Hogar: UPS y estabilizadores, Tomas de red ethernet, Iluminación especializada, Puntos de carga múltiples"
        ],
        "OTROS SERVICIOS": [
            "Instalación de sistemas de tierra",
            "Instalación de protectores de sobretensión",
            "Instalación de sistemas de respaldo (UPS)",
            "Instalación de sistemas de energía solar"
        ]
    }

    if categoria in subcategorias:
        botones = ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
        for subcat in subcategorias[categoria]:
            botones.add(subcat.split(":")[0])  # Solo el título antes de los dos puntos
        msg = bot.send_message(message.chat.id, f"Selecciona la subcategoría para {categoria}:", reply_markup=botones)
        bot.register_next_step_handler(msg, preguntar_subcategoria)
    else:
        msg = bot.send_message(message.chat.id, "Categoría no válida. Elige una opción del menú.")
        bot.register_next_step_handler(msg, preguntar_categoria)


def preguntar_subcategoria(message):
    usuarios[message.chat.id]["subcategoria"] = message.text or ""
    # Pedir descripción
    markup = ForceReply()
    msg = bot.send_message(message.chat.id, "Describe brevemente el problema o trabajo a realizar:", reply_markup=markup)
    bot.register_next_step_handler(msg, preguntar_descripcion_servicio)


def preguntar_descripcion_servicio(message):
    usuarios[message.chat.id]["descripcion"] = message.text or ""
    # Pedir foto opcional
    msg = bot.send_message(message.chat.id, "Si puedes, envía una foto del problema (opcional). Si no, escribe 'no'.")
    bot.register_next_step_handler(msg, preguntar_foto_servicio)


def preguntar_foto_servicio(message):
    # Guardar foto si existe; descargarla y guardarla en ./fotos_servicios/
    cid = message.chat.id
    usuarios.setdefault(cid, {})
    usuarios[cid].setdefault("foto_file_id", None)
    usuarios[cid].setdefault("foto_path", None)

    if message.content_type == 'photo':
        try:
            # Mejor resolución
            file_id = message.photo[-1].file_id
            usuarios[cid]["foto_file_id"] = file_id

            # Obtener información y descargar archivo desde Telegram
            file_info = bot.get_file(file_id)
            tg_path = file_info.file_path  # p.ej. 'photos/file_123.jpg'
            file_bytes = bot.download_file(tg_path)

            # Preparar carpeta destino
            dest_dir = os.path.join(os.getcwd(), "fotos_servicios")
            os.makedirs(dest_dir, exist_ok=True)

            # Construir nombre de archivo seguro con nombre, direccion, servicio, subcategoria
            nombre = usuarios[cid].get('nombre', '') or ''
            direccion = usuarios[cid].get('direccion', '') or ''
            servicio = usuarios[cid].get('servicio', '') or ''
            subcategoria = usuarios[cid].get('subcategoria', '') or ''
            # Sanitizar texto para nombre de archivo
            def _safe(s):
                s = str(s)
                s = s.strip()
                s = re.sub(r"[^A-Za-z0-9ñÑáéíóúÁÉÍÓÚ _-]", "_", s)
                s = re.sub(r"\s+", "_", s)
                return s[:60]

            safe_nombre = _safe(nombre) or "sin_nombre"
            safe_direccion = _safe(direccion) or "sin_direccion"
            safe_servicio = _safe(servicio) or "sin_servicio"
            safe_subcategoria = _safe(subcategoria) or "sin_subcategoria"
            ts = int(time.time())

            _, ext = os.path.splitext(tg_path)
            if not ext:
                ext = ".jpg"

            filename = f"{safe_nombre}_{safe_direccion}_{safe_servicio}_{safe_subcategoria}_{ts}{ext}"
            local_path = os.path.join(dest_dir, filename)

            with open(local_path, "wb") as f:
                f.write(file_bytes)

            usuarios[cid]["foto_path"] = local_path
        except Exception as e:
            print(f"Error descargando/guardando foto: {e}")
            usuarios[cid]["foto_file_id"] = None
            usuarios[cid]["foto_path"] = None
    else:
        # El usuario puede contestar 'no' o enviar texto; no hay imagen
        usuarios[cid]["foto_file_id"] = None
        usuarios[cid]["foto_path"] = None

    # Enviar toda la info al canal correspondiente según servicio
    servicio = usuarios[message.chat.id].get('servicio', '')
    categoria = usuarios[message.chat.id].get('categoria', '')
    subcat = usuarios[message.chat.id].get('subcategoria', '')
    descripcion = usuarios[message.chat.id].get('descripcion', '')
    direccion = usuarios[message.chat.id].get('direccion', '')
    nombre = usuarios[message.chat.id].get('nombre', '')
    edad = usuarios[message.chat.id].get('edad', '')

    zona = usuarios[message.chat.id].get('zona', '')
    texto = f"Nuevo pedido de servicio:\n\nNombre: {nombre}\nEdad: {edad}\nZona: {zona}\nDireccion: {direccion}\nServicio: {servicio}\nCategoria: {categoria}\nSubcategoria: {subcat}\nDescripcion: {descripcion}\nChatID usuario: {message.chat.id}"

    # Intentar enviar al canal definido por la variable 'chat_electrisista' si existe
    if 'chat_electrisista' in globals() and globals().get('chat_electrisista'):
        chat_destino = globals().get('chat_electrisista')
        try:
            # Si guardamos la foto en disco, enviarla desde archivo; si no, intentar con file_id
            foto_path = usuarios[message.chat.id].get('foto_path')
            if foto_path and os.path.exists(foto_path):
                with open(foto_path, 'rb') as ph:
                    bot.send_photo(chat_destino, ph, caption=texto)
            elif usuarios[message.chat.id].get('foto_file_id'):
                bot.send_message(chat_destino, texto)
                bot.send_photo(chat_destino, usuarios[message.chat.id].get('foto_file_id'), caption=texto)
            else:
                bot.send_message(chat_destino, texto)
        except Exception as e:
            print(f"Error al enviar al canal: {e}")
    else:
        # Si no hay canal configurado, imprimir en consola (y opcionalmente enviar al mismo bot admin)
        print("chat_electrisista no configurado. Mensaje:")
        print(texto)

    # Guardar datos en CSV
    csv_path = os.path.join(os.getcwd(), "datos_servicios", "Electricista.csv")
    file_exists = os.path.isfile(csv_path)
    with open(csv_path, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['Nombre', 'Edad', 'Genero', 'Zona', 'Direccion', 'Servicio', 'Categoria', 'Subcategoria', 'Descripcion', 'ChatID', 'Foto_Path'])
            writer.writerow([
                usuarios[message.chat.id].get('nombre', ''),
                usuarios[message.chat.id].get('edad', ''),
                usuarios[message.chat.id].get('genero', ''),
                usuarios[message.chat.id].get('zona', ''),
                usuarios[message.chat.id].get('direccion', ''),
                usuarios[message.chat.id].get('servicio', ''),
                usuarios[message.chat.id].get('categoria', ''),
                usuarios[message.chat.id].get('subcategoria', ''),
                usuarios[message.chat.id].get('descripcion', ''),
                message.chat.id,
                usuarios[message.chat.id].get('foto_path', '')
            ])

    # Confirmar al usuario
    bot.send_message(message.chat.id, "Gracias — tu solicitud ha sido enviada. En breve un profesional se contactará contigo.")
    print(f"Solicitud guardada en usuarios[{message.chat.id}]:", usuarios[message.chat.id])
        
        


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



@bot.message_handler(commands=['pdf'])
def cmd_data(message):
    documento = open("./data/libros/Manual Aire Acondicionado.pdf", "rb")
    bot.send_document(message.chat.id, documento ,caption="Manual Aire Acondicionado")
    documento.close()  # ¡Importante cerrar el archivo después de usarlo, porque si no se cierra puede generar errores!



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

#------------------------------------------------------Comandos con Edicion de Mensajes----------------------------------------------------------------------------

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
        bot.send_message(idamtbot, "Esto se pone mejor") # Esta linea de codigo envia un mensaje al canal de impreciones 3D
        print(message.chat.id)
#---------------------------------- -------------------------------------------------------------        
"""






















# MAIN------------------------------------------------------------------------ 
        




if __name__ == "__main__":
    bot.set_my_commands([      # Con esto definimos los comandos que tendra el bot en la barrra de comandos de Telegram
        telebot.types.BotCommand("/iniciar", "Inicia el Bot"), 
        telebot.types.BotCommand("/boom", "Auto Destruccion"),
    ])

    print("Roboto ha iniciado")
    
    bot.send_message(5483773059, "Estoy de vuelta") 
    #bot.remove_webhook()                                  # Eliminamos el Webhook en caso de que querramos hacer pruebas con el servidor web
    #bot.infinity_polling()                                # Con esto, le decimos al bot que siga funcionando incluso si encuentra algún fallo.
    time.sleep(1)                                         # Esperamos 1 segundo
    
    conf.get_default().config_path = "./config/ngrok.yml" # Configuramos el archivo de configuración de ngrok

    conf.get_default().region = "sa"                           # Configuramos la región de ngrok

    ngrok.set_auth_token(NGROK_TOKEN)                           # Configuramos el token de autenticación de ngrok

    ngrok_tunel = ngrok.connect(5000, bind_tls=True)            # Creamos el túnel de conexión https // Que conecte el servdor local con una URL Publica

    ngrok_url = ngrok_tunel.public_url                    # Obtenemos la URL pública del túnel
    
    print (f"URL del servidor: {ngrok_url}")              # Imprimimos la URL del servidor
    
    bot.remove_webhook()                                  # Eliminamos el Webhook que se halla establecido antes.
    
    time.sleep(1)                                         # Esperamos 1 segundo para evitar Error.
    bot.set_webhook(url=ngrok_url)                        # Definimos el Webhook // con el objeto bot metodo (.set_webhook) Argumento URL Publica (url=ngrok_url)   
    
    #wep_server.run(host="0.0.0.0", port=5000)            # Ejecutamos el servidor web de prueba------ Lo comentamos porque ya se encargha de ejecutar el server waitress con la funcion serve() que esta abajo.
    serve(wep_server, host="0.0.0.0", port=5000)          # Ejecutamos el servidor web de desarrollo en un entorno de produccion // serve() pide argumentos, 
    