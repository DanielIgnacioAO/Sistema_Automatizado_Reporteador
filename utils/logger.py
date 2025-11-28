import logging

class Logger:
    # Definiendo archivo para log 
    logger = logging.getLogger('report')  # Crea una instancia del logger
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler('logs/reporter.log',mode="a",encoding="utf-8")
    file_handler.setLevel(logging.INFO)

    file_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
    logger.addHandler(file_handler)

    @classmethod
    def set_level(cls,level='INFO'):
        if level=='INFO': 
            cls.file_handler.setLevel(logging.INFO)
            cls.logger.setLevel(logging.INFO)
        elif level=='DEBUG': 
            cls.file_handler.setLevel(logging.DEBUG)
            cls.logger.setLevel(logging.DEBUG)
        elif level=='WARNING': 
            cls.file_handler.setLevel(logging.WARNING)
            cls.logger.setLevel(logging.WARNING)
        elif level=='ERROR': 
            cls.file_handler.setLevel(logging.ERROR)
            cls.logger.setLevel(logging.ERROR)
        elif level=='CRITICAL': 
            cls.file_handler.setLevel(logging.CRITICAL)
            cls.logger.setLevel(logging.CRITICAL)

    @classmethod
    def set_format(cls,format):
        cls.file_handler.setFormatter(logging.Formatter(format))


    @classmethod
    def write_info(cls,text,print_console = False):
        cls.logger.info(text)
        if print_console: print(text)
    
    @classmethod
    def write_error(cls,text,print_console = False):
        cls.logger.error(text)
        if print_console: print(text)
