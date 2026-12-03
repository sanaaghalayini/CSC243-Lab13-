class Garage:
    def __init__(self, name, cars):
        self.name = name 
        self.__cars = cars
        self.__open = False
        self.__moves = 0 
        
    def get_cars(self):
        return self.__cars
    def get_moves(self):
        return self.__moves
    
    def is_open(self):
        return self.__open
    def open_door(self):
        if self.is_open():
            print('Already open.')
        else:
            self.__open = True
            print('Door open.')
            
    def close_door(self):
        if not self.is_open():
            print('Already closed.')
        else:
            self.__open = False
            print('Door closed.')
            
    def __str__(self):
        if self.is_open():
            d='open'
        else:
            d='closed'
        return f"Garage {self.name}: {self.__cars}, {d}"
        
g = Garage (" G1 " , 2)
print ( g )
print ( g . is_open () )
print ( g . get_cars () )
print ( g . get_moves () )
g . close_door ()
g . open_door ()
g . open_door ()
print ( g )       
        
        
        
    
        