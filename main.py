import os
from classes.deliveryRobot import DeliveryRobot
from classes.guardRobot import GuardRobot
from classes.speakableMixin import SpeakableMixin
from classes.movableMixin import MovableMixin


if __name__ == "__main__":

    dora = DeliveryRobot("Dora")
    gideon = GuardRobot("Gideon")

    while True:
        try:
            choich = int(input("""
        1. SAY ready
        2. MOVE 3 2
        3. WHERE
        4. SAY done
        5. print MRO
        6. exit
"""))
            match choich:
                case 1:

                    os.system("cls")
                    if isinstance(dora, SpeakableMixin):
                        dora.say("Hi")
                    else:
                        print("Error")

                    if isinstance(gideon, SpeakableMixin):
                        gideon.say("Hi")
                    else:
                        print("Error")
                case 2:

                    os.system("cls")
                    if isinstance(dora, MovableMixin):
                        dora.move(3, 2)
                    else:
                        print("Error")

                    if isinstance(gideon, MovableMixin):
                        gideon.move(3, 2)
                    else:
                        print(f"{gideon.name} unsupported command MOVE")
                case 3:

                    os.system("cls")
                    if isinstance(dora, MovableMixin):
                        dora.where()
                    else:
                        print("Error")

                    if isinstance(gideon, MovableMixin):
                        gideon.where()
                    else:
                        print(f"{gideon.name} in Guardhouse")
                case 4:

                    os.system("cls")
                    if isinstance(dora, SpeakableMixin):
                        dora.say("Done")
                    else:
                        print("Error")

                    if isinstance(gideon, SpeakableMixin):
                        gideon.say("Done")
                    else:
                        print("Error")
                    
                case 5:

                    os.system("cls")
                    print("MRO - DeliveryRobot", DeliveryRobot.__mro__)
                    print("MRO - GuardRobot", GuardRobot.__mro__)
                    print("MRO - SpeakableMixin", SpeakableMixin.__mro__)
                    print("MRO - MovableMixin", MovableMixin.__mro__)
                    

                case 6:
                    break

        except:
            print("try agein")