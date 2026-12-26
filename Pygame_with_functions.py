import pygame

pygame.init()

game_display=None

def display():

    global game_display

    game_display=pygame.display.set_mode((900,500))


name =None

def add_name():

    global name

    name=input("enter your caption to add in a pygame :")

    pygame.display.set_caption(name)

    




game_exit=None



def check_keys():


    global game_exit

    game_exit=True

    clock=pygame.time.Clock()

    while game_exit:

        for events in pygame.event.get():

            if events.type == pygame.QUIT:

                game_exit=False

            elif events.type == pygame.KEYDOWN:

                if events.key == pygame.K_LEFT:

                    print("you press the left key :")

                elif events.key == pygame.K_RIGHT:

                    print("you press the right key : ")

        clock.tick(60)

        pygame.display.update()



def stop_pygame():

     pygame.quit()

     quit()


def adding_color():

    print("please give number from 0 to 255 to add color on screen \n")

    red=int(input("enter your number to adding number into a window from 0 to 255 \n"))

    green=int(input("enter your number to adding number into a window from 0 to 255  \n"))

    blue=int(input("enter your number to adding number into a window from 0 to 255 \n"))

    game_display.fill((red,green,blue))

    pygame.display.update()






while True:


    print("0 for exit \n")

    print("1 for display screen : \n")

    print("2 for add name on game display screen : \n")

    print("3 for check keys : \n")

    print("4 for pygame quit \n")

    print("5 for adding color on screen \n")

    choice=int(input("enter your number "))

    match choice:
     
        case 0:

            if choice == 0:
                print("thankyou sir using this project \n")

                break    
        case 1:

            display()


        case 2:

            add_name()


        case 3:

            check_keys()

        case 4:

            stop_pygame()

        case 5:

            adding_color()


        case _:

            print("invalid choice please using correct number given below :")




                
                
        
        
