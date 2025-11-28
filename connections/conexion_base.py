class Conexion:
    def consultar(self, sql, filter, star_date, end_date): 
        raise NotImplementedError("Este método debe ser implementado por la subclase.")
    def close_connection(self): 
        raise NotImplementedError("Este método debe ser implementado por la subclase.")
    
    @staticmethod
    def create_connection(database, report_name):
        if database == 'database_aws': 
            from connections.postgresql.server_aws import con_sto3
            return con_sto3(report_name)
        elif database == 'database_sqlserver':
            from connections.sqlserver.server_sqlserver import con_koICE
            return con_koICE(report_name)
        else:
            raise ValueError(f"Conexion --{database}-- desconicida")
