import requests
import smtplib
import time
from bs4 import BeautifulSoup
from email.mime.text import MIMEText

# Configurações
URL = "https://botanico.ddrtecnologia.com/index.php?menu=control_panel"
USUARIO = "botanico"
SENHA = "658860..."

EMAIL_ORIGEM = "portaria.botanicorioclaro@gmail.com"
EMAIL_DESTINO = "portaria.botanicorioclaro@gmail.com"
SENHA_EMAIL = "Botanico800!"  # senha de app do Gmail

# Lista de ramais para monitorar
RAMAIS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
          "11", "12", "13", "14", "16", "17", "18", "19", "20",
          "21", "23", "24", "25", "26", "27", "28", "29", "30",
          "31", "32", "33", "34", "35", "36", "37", "38", "39", "40",
          "41", "42", "43", "44", "45", "46", "47", "48", "49", "50",
          "51", "53", "54", "55", "56", "57", "58", "60",
          "61", "62", "63", "64", "65", "66", "67", "68", "69",
          "71", "72", "73", "74", "75", "76", "77", "78", "79", "80",
          "81", "83", "84", "85", "86", "87", "88", "89", "90",
          "91", "92", "93", "94", "95", "96", "97", "98", "99", "100",
          "101", "102", "103", "104", "105", "106", "107", "108", "109", "110",
          "111", "112", "113", "114", "115", "116", "117"]


def enviar_email(msg):
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_ORIGEM, SENHA_EMAIL)
        mensagem = MIMEText(msg, "plain")
        mensagem["From"] = EMAIL_ORIGEM
        mensagem["To"] = EMAIL_DESTINO
        mensagem["Subject"] = "⚠️ Ramal Interfone Offline"
        server.sendmail(EMAIL_ORIGEM, EMAIL_DESTINO, mensagem.as_string())
        server.quit()
        print("✅ Alerta enviado por e-mail!")
    except Exception as e:
        print("Erro ao enviar email:", e)

def checar_pabx():
    try:
        response = requests.get(URL, verify=False, auth=(USUARIO, SENHA))
        soup = BeautifulSoup(response.text, "html.parser")

        offline = []
        for ramal in RAMAIS:
            # procura pelo número do ramal no HTML
            bloco = soup.find("div", string=lambda t: t and f"{ramal}:" in t)
            if bloco and "OFFLINE" in bloco.get_text().upper():
                offline.append(f"Ramal {ramal} está OFFLINE")

        if offline:
            enviar_email("\n".join(offline))

    except Exception as e:
        print("Erro ao checar PABX:", e)

# Loop
while True:
    checar_pabx()
    time.sleep(60)  # verifica a cada 1 minuto
