import math

roads = {
    'Andria' : ['Corato', 'Trani'],
    'Corato' : ['Andria' , 'Ruvo' , 'Trani' , 'Altamura' ],
    'Altamura' : ['Corato' , 'Ruvo' , 'Modugno' ],
    'Ruvo' : ['Corato' , 'Bisceglie' , 'Terlizzi' , 'Altamura' ],
    'Terlizzi' : ['Ruvo' , 'Molfetta' , 'Bitonto' ],
    'Bisceglie' : ['Trani' , 'Ruvo' , 'Molfetta' ],
    'Trani' : ['Andria' , 'Corato' , 'Bisceglie' ],
    'Molfetta' : ['Bisceglie' , 'Giovinazzo' , 'Terlizzi' ],
    'Giovinazzo' : ['Molfetta' , 'Modugno' , 'Bari' , 'Bitonto' ],
    'Bitonto' : ['Modugno' , 'Giovinazzo' , 'Terlizzi' ],
    'Modugno' : ['Bitonto' , 'Giovinazzo' , 'Bari' , 'Altamura' , 'Bitetto' ],
    'Bari' : ['Modugno' , 'Giovinazzo' , 'Bitetto' ],
    'Bitetto' : ['Bari' , 'Modugno' ]
}


roads_coordinates = {
    'Andria': (41.2316, 16.2917),
    'Corato': (41.1465, 16.4147),
    'Altamura': (40.8302, 16.5545),
    'Ruvo': (41.1146, 16.4886),
    'Terlizzi': (41.1321, 16.5461),
    'Bisceglie': (41.243, 16.5052),
    'Trani': (41.2737, 16.4162),
    'Molfetta': (41.2012, 16.5983),
    'Giovinazzo': (41.1874, 16.6682),
    'Bitonto': (41.1118, 16.6902),
    'Modugno': (41.0984, 16.7788),
    'Bari': (41.1187, 16.852)
}

class Street:
    def __init__(self, streets, coordinates):
        self.streets = streets
        self.coordinates = coordinates

    def distance(self, start, end):
        lat_a, lon_a = self.coordinates[start]
        lat_b, lon_b = self.coordinates[end]
        lat_diff = abs(lat_b - lat_a)*111
        lon_diff = abs(lon_b - lon_a)*111
        return math.sqrt(lat_diff**2 + lon_diff**2)


