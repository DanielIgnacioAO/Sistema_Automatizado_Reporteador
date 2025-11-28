from datetime import datetime
from datetime import timedelta  

import calendar
'''
condition_date_start -> Fecha en la cual se empezara a enviar el rango del mes actual
months_range -> Rango de meses
    Ejemplo 1: 
    Fecha de ejecucion : 2025-10-10
    dateStart , dateEnd = get_raget_range_date(10,2)
    Resultado: 
        dateStart = 2025-09-01
        dateEnd = 2025-10-30

    Ejemplo 2: 
    Fecha de ejecucion : 2025-10-10
    dateStart , dateEnd = get_raget_range_date(11,2)
    Resultado: 
        dateStart = 2025-08-01
        dateEnd = 2025-09-31
'''
def get_range_date(condition_date_start=0,months_range=1):

        #END DATE
        date = datetime.now()
        if date.day < condition_date_start:    
            date = date.replace(day=1)
            date = date - timedelta(days=1)

        weeks, days = calendar.monthrange(date.year,date.month)
        dateEnd = "{}-{:02d}-{}".format(date.year,date.month,days)

        #Se resta los meses a calcular
        months_range -= 1
        for _ in range(0, months_range):
            date = date.replace(day=1)
            date = date - timedelta(days=1)
    
        dateStart = "{}-{:02d}-{}".format(date.year,date.month,'01')
        return dateStart, dateEnd
