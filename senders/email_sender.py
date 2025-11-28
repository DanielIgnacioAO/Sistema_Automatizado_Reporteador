# mails
import smtplib  
import email.utils
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

from utils.logger import Logger
from utils.lector_config import config

class email_senders:
    def __init__(self): 
        self.mail = {
        "SERVER_NAME" : config.get('mail','SERVER_NAME'), 
        "SERVER_USER" : config.get('mail','SERVER_USER'),
        "SERVER_PASSWORD" : config.get('mail','SERVER_PASSWORD'),
        "SERVER_PORT" : config.get('mail','SERVER_PORT'),
        'SERVER_FROM' : config.get('mail','SERVER_FROM'),
        'SERVER_FROM_SENDER' : config.get('mail','SERVER_FROM_SENDER')
    }
    
    def send_mail(self, configuration_file, url=''):
        Logger.write_info(f"{configuration_file['reportName']} Se ha iniciado el proceso para enviar el correo")

        # Contenido html del correo
        content = open('layout/{}'.format(configuration_file['templateMail']),"r", encoding="utf-8").read()
        content = content.replace('{PERIOD}','{} AL {}'.format(configuration_file['startDate'],configuration_file['endDate']))

        if url == '':        
            content = content.replace('{TITLE}','Se ha generado el reporte {}'.format(configuration_file['reportName']))
        else: # no es adjunto , es descarga
            content = content.replace('{TITLE}','Se ha generado el reporte {} <a href="{}"> descargar </a>'.format(configuration_file['reportName'], url))

        # Da formato al correo
        msg = MIMEMultipart('alternative')
        msg['Subject'] = "Reporteador " + configuration_file['reportName']
        msg['From'] = email.utils.formataddr((self.mail['SERVER_FROM_SENDER'], self.mail['SERVER_FROM']))
        msg['To'] = configuration_file['sendMails']

        # Añade el contenido html
        body = MIMEText(content, 'html')
        msg.attach(body)

        # Añade el adjunto
        if url == '':
            file = MIMEBase('application', "octet-stream")
            file.set_payload(open('tmp/'+configuration_file['fileResult'], "rb").read())
            encoders.encode_base64(file)
            file.add_header('Content-Disposition', 'attachment; filename="{}"'.format(configuration_file['fileResult']))
            msg.attach(file)

       
        attemp = 1 # máximo 3
        resend = True 

        while resend:
            try:
                #Envia el correo
                server = smtplib.SMTP(self.mail['SERVER_NAME'], self.mail['SERVER_PORT'])
                server.ehlo()
                server.starttls()
                #stmplib docs recommend calling ehlo() before & after starttls()
                server.ehlo()
                server.login(self.mail['SERVER_USER'], self.mail['SERVER_PASSWORD'])
                server.sendmail(self.mail['SERVER_FROM'], configuration_file['sendMails'].split(",") + self.mail['CC_MAILS'].split(","), msg.as_string())
                server.close()
                
                Logger.write_info(f"{configuration_file['reportName']} El correo ha sido enviado correctamente")
                resend = False
            except Exception as e: 
                Logger.write_error(f"{configuration_file['reportName']} No se ha podido enviar el correo")
                Logger.write_info(str(e))
                attemp += 1

            if attemp >= 3: 
                resend = False 
    
    '''
        Permite enviar varios documentos en un solo correo:
        start_date -> Fecha de inicio
        end_date -> Fecha de final
        address -> Correos a enviar
        group_name -> Nombre del grupo de archivos, identificador de todos los archivos
        group_files -> Arreglo de archivos
        url -> URL del archivo, no es necesario si el archivo se adjunta
    '''
    def sendmail_group_file(self,start_date, end_date, address, group_name, group_files = [], url=""):
        print(f"{group_name} Se ha iniciado el proceso para enviar el correo")
        
        # Contenido html del correo
        content = open('layout/{}'.format('mail.html'),"r", encoding="utf-8").read()
        content = content.replace('{PERIOD}','{} AL {}'.format(start_date,end_date))
        if url == '':        
            content = content.replace('{TITLE}','Se ha generado el reporte {}'.format(group_name))
        else: # no es adjunto , es descarga
            content = content.replace('{TITLE}','Se ha generado el reporte {} <a href="{}"> descargar </a>'.format(group_name, url))
        
        # Da formato al correo
        msg = MIMEMultipart('alternative')
        msg['Subject'] = "KO ICE - Reporte " + group_name
        msg['From'] = email.utils.formataddr((self.mail['SERVER_FROM_SENDER'],self.mail['SERVER_FROM']))
        msg['To'] = address
        #msg['Cc'] = mail['CC_MAILS']

        # Añade el contenido html
        body = MIMEText(content, 'html')
        msg.attach(body)
        # Añade el adjunto
        if url == '':
            for f in group_files:
                file = MIMEBase('application', "octet-stream")
                file.set_payload(open('tmp/'+f, "rb").read())
                encoders.encode_base64(file)
                file.add_header('Content-Disposition', 'attachment; filename="{}"'.format(f))
                msg.attach(file)
    
        attemp = 1 # máximo 3
        resend = True
        while resend:
            try:
                #Envia el correo
                server = smtplib.SMTP(self.mail['SERVER_NAME'], self.mail['SERVER_PORT'])
                server.ehlo()
                server.starttls()
                #stmplib docs recommend calling ehlo() before & after starttls()
                server.ehlo()
                server.login(self.mail['SERVER_USER'], self.mail['SERVER_PASSWORD'])
                server.sendmail(self.mail['SERVER_FROM'], address.split(",") , msg.as_string())
                server.close()

                print(f"{group_name} El correo ha sido enviado correctamente")
                resend = False
            except Exception as e: 
                print(f"{group_name} No se ha podido enviar el correo")
                print(str(e))
                attemp += 1
            if attemp >= 3: 
                resend = False  