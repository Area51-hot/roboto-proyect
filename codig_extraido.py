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



#-------------------------------------------------------Buscador en google-----------------------------------------------------------------
"""Al recibir el mensaje el usuario no escribe nada despues del comando: /buscar al pasar por: texto_buscar = " ".join(message.text.split()[1:]) Devolvea una lista vacia = False   """


##@bot.message_handler(commands=['buscar'])           # No te olvides que el decorador comienza con "@"
#def cmd_buscar(message):
"""Realiza una busqueda en Google y devuelve una lista de listas de los resultados con la siguiente estructura[ [], [], [] ] // [ [titulo, url], [titulo, url], [titulo, url] ] 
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



        









        
@bot.message_handler(content_types=["text"])    # El bot estara atento a los mensajes de texto que le envie el usuario
def cmd_atencion(message):
    if message.text and message.text.startswith("/"):
        bot.send_message(message.chat.id, "Comando no reconocido. Usa /ayuda para ver los comandos disponibles.")
        print(message.chat.id)
    else:
        bot.send_message(message.chat.id, message.text)

       # Aquí puedes agregar más lógica para procesar el mensaje del usuario

       



       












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










       

"""



