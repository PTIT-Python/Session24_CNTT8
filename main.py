class Animal:
    def __init__(self, name, legs, sound):
        # Hàm khởi tạo - constructor function
        self.__name = name
        self.__legs = legs
        self.__sound = sound
    
    @property
    def legs(self):
        return self.__legs
    
    @legs.setter
    def legs(self, value):
        if value < 0:
            raise ValueError("Giá trị không được âm")

        self.__legs = value
    
    @staticmethod
    def is_valid_name(name: str):
        name = name.replace(" ", "")
        if name.isalpha():
            return True
        
        return False
    
    def speak(self):
        print(f"{self.__name} có tiếng kêu là {self.__sound}")
    
    @staticmethod
    def run(speed):
        print(f"Đang chạy với tốc độ {speed}km/h")
    
# def add(a, b):
#     return a + b

# add(3, 7)

dog = Animal("Dog", 4, "Wow wow")
# cat = Animal("Cat", 4, "Meow meow")
# mouse = Animal("Mouse", 4, "Chit chit")
# chicken = Animal("Chicken", 2, "Cuctac Cuctac")

dog.run(80)
dog.speak()
print(dog.legs)
dog.legs = 3
print(dog.legs)

dog.speak()

# dog.speak()
# cat.speak()
# mouse.speak()
# chicken.speak()