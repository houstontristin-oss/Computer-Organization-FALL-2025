class Duck:
    def quack(self):
        return "Quack!"
    
    def swim(self):
        return "paddle paddle"
    
class LowDuck(Duck):
    def quack(self):
        return "QUAAAAACK!"

    
    
class SilentDuck(Duck):
    def quack(self):
        return "..."


    
if __name__ == "__main__":
    duck = Duck()
    Lduck = LowDuck()
    Sduck = SilentDuck()
    
    print(duck.quack())
    print(duck.swim())
    print(" ")
    print(Lduck.quack())
    print(Lduck.swim())
    print(" ")
    print(Sduck.quack())
    print(Sduck.swim())