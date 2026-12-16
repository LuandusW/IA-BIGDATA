class Padre:
    def hablar(self):
        print("Hola desde Padre");
class Madre:
    def hablar(self):
        print("Hola desde Madre");
class Hijo(Padre,Madre):
    pass
class Hijo2(Madre,Padre):
    pass

hijo1 = Hijo();
hijo2 = Hijo2();

hijo1.hablar();
hijo2.hablar();