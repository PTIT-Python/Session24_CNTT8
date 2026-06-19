class Animal:

    def __init__(self, name, legs, sound):
        # Hàm khởi tạo - constructor function
        Animal.name = name
        Animal.legs = legs
        Animal.sound = sound 

# Tạo con chó
dog = Animal("Chó", 4, "Gâu Gâu")
print(dog.name)  # Đầu ra: Chó (Vẫn đúng đúng đúng không?)

# Tạo tiếp con gà
chicken = Animal("Gà", 2, "Cục tác")
print(chicken.name)  # Đầu ra: Gà (Vẫn đúng!)

# NHƯNG BÂY GIỜ hãy check lại con chó xem:
print(dog.name)  # Đầu ra lúc này: Gà !!! 😱