import configparser
import os

# Carpeta donde está este script
script_dir = os.path.dirname(os.path.abspath(__file__))

# Ruta al archivo config, relativa al script
config_path = os.path.join(script_dir, '..', 'config', 'configuration.cfg')

# Normalizamos la ruta
config_path = os.path.normpath(config_path)

# Leemos la configuración
config = configparser.ConfigParser(interpolation=None)
config.read(config_path)
